#!/usr/bin/env python3
"""Fixed-catalog SellerSprite V2 caller through the Wenmai scoped MCP gateway."""

import json
import os
from pathlib import Path
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
import uuid
import zipfile


PACKAGE = Path(__file__).resolve().parents[1]
DEFAULT_ORIGIN = "https://all-api.wenmai-ai.com"
GATEWAY_PATH = "/mcp/SELLERSPRITE_V2_MCP"


def catalog():
    with zipfile.ZipFile(PACKAGE / "references/tools.zip") as archive:
        return {tool["name"]: tool for tool in json.loads(archive.read("tools.json"))["tools"]}


def validate(value, schema, path="arguments"):
    if value is None and schema.get("type") != "null":
        raise ValueError(f"{path} 不接受 null；未指定的可选参数请省略")
    if "enum" in schema and value not in schema["enum"]:
        raise ValueError(f"{path} 不在允许值中")
    kind = schema.get("type")
    checks = {
        "object": lambda v: isinstance(v, dict),
        "array": lambda v: isinstance(v, list),
        "string": lambda v: isinstance(v, str),
        "boolean": lambda v: isinstance(v, bool),
        "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
        "number": lambda v: isinstance(v, (int, float)) and not isinstance(v, bool),
    }
    if kind in checks and not checks[kind](value):
        raise ValueError(f"{path} 必须为 {kind}")
    if isinstance(value, dict):
        properties = schema.get("properties", {})
        missing = [k for k in schema.get("required", []) if k not in value]
        if missing:
            raise ValueError(f"{path} 缺少必填字段：{', '.join(missing)}")
        if schema.get("additionalProperties") is False:
            extra = set(value) - set(properties)
            if extra:
                raise ValueError(f"{path} 不支持字段：{', '.join(sorted(extra))}")
        for key, child in value.items():
            if key in properties:
                validate(child, properties[key], f"{path}.{key}")
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0) or len(value) > schema.get("maxItems", float("inf")):
            raise ValueError(f"{path} 数量超出限制")
        if schema.get("uniqueItems") and len({json.dumps(v, sort_keys=True) for v in value}) != len(value):
            raise ValueError(f"{path} 不允许重复值")
        for index, child in enumerate(value):
            validate(child, schema.get("items", {}), f"{path}[{index}]")
    if isinstance(value, str):
        if len(value) < schema.get("minLength", 0) or len(value) > schema.get("maxLength", float("inf")):
            raise ValueError(f"{path} 字符长度超出限制")
        if "pattern" in schema and not re.search(schema["pattern"], value):
            raise ValueError(f"{path} 不符合格式")
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if value < schema.get("minimum", -float("inf")) or value > schema.get("maximum", float("inf")):
            raise ValueError(f"{path} 数值超出限制")


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, msg, headers, newurl):
        return None


def parse_response(text, request_id):
    if text.lstrip().startswith("{"):
        response = json.loads(text)
        return checked_response(response, request_id)
    candidates = []
    for event in text.replace("\r\n", "\n").split("\n\n"):
        data = "\n".join(line[5:].lstrip() for line in event.splitlines() if line.startswith("data:"))
        if not data:
            continue
        try:
            response = json.loads(data)
        except json.JSONDecodeError:
            continue
        if isinstance(response, dict) and ("result" in response or "error" in response):
            candidates.append(response)
    for response in candidates:
        if isinstance(response, dict) and response.get("id") == request_id:
            return checked_response(response, request_id)
    raise ValueError("未收到与本次请求匹配的 MCP JSON/SSE 结果")


def checked_response(response, request_id):
    if (not isinstance(response, dict) or response.get("jsonrpc") != "2.0"
            or response.get("id") != request_id
            or ("result" in response) == ("error" in response)
            or not isinstance(response.get("result", response.get("error")), dict)):
        raise ValueError("MCP 响应信封无效或请求 id 不匹配")
    result = response.get("result")
    if isinstance(result, dict) and "content" in result and not isinstance(result["content"], list):
        raise ValueError("MCP content 必须为数组")
    for item in result.get("content", []) if isinstance(result, dict) else []:
        if not isinstance(item, dict):
            raise ValueError("MCP content 项必须为对象")
        if item.get("type") == "text" and not isinstance(item.get("text"), str):
            raise ValueError("MCP text 必须为字符串")
    return response


def business_payloads(response):
    result = response.get("result", {})
    if not isinstance(result, dict):
        return []
    payloads = [result.get("structuredContent"), result]
    content_items = result.get("content", [])
    for content in content_items if isinstance(content_items, list) else []:
        if isinstance(content, dict) and content.get("type") == "text":
            try:
                payloads.append(json.loads(content.get("text", "")))
            except json.JSONDecodeError:
                pass
    return [item for item in payloads if isinstance(item, dict)]


def failed(response):
    if response.get("error") or not 200 <= response.get("httpStatus", 200) < 300:
        return True
    result = response.get("result", {})
    if not isinstance(result, dict) or "result" not in response:
        return True
    if "content" in result and not isinstance(result["content"], list):
        return True
    if isinstance(result, dict) and result.get("isError") is True:
        return True
    return any(payload.get("error") or payload.get("success") is False for payload in business_payloads(response))


def redact(value, key):
    if isinstance(value, str):
        if value.lstrip().startswith(("{", "[")):
            try:
                decoded = json.loads(value)
                return json.dumps(redact(decoded, key), ensure_ascii=False)
            except json.JSONDecodeError:
                pass
        return value.replace(key, "[REDACTED]") if key else value
    if isinstance(value, dict):
        return {redact(k, key): redact(v, key) for k, v in value.items()}
    if isinstance(value, list):
        return [redact(v, key) for v in value]
    return value


def call_tool(tool, arguments, api_key=None, origin=None, timeout=None):
    tools = catalog()
    if tool not in tools:
        raise ValueError("不支持的卖家精灵 V2 工具")
    if not isinstance(arguments, dict):
        raise ValueError("arguments 必须为 JSON 对象")
    validate(arguments, tools[tool]["inputSchema"])
    key = api_key or os.environ.get("WENMAI_API_KEY") or os.environ.get("WENMAI_SECRET_KEY")
    if not key:
        raise ValueError("缺少 WENMAI_API_KEY；请在本机配置，不要在对话中粘贴密钥")
    origin = origin or os.environ.get("WENMAI_API_ORIGIN") or os.environ.get("WENMAI_GATEWAY_ORIGIN") or DEFAULT_ORIGIN
    parsed = urlsplit(origin)
    if parsed.scheme not in ("https", "http") or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("网关 origin 不合法")
    loopback = parsed.hostname in ("127.0.0.1", "localhost", "::1")
    relay = loopback and bool(re.fullmatch(r"/r/[a-f0-9]{48}/?", parsed.path))
    if (parsed.path not in ("", "/") and not relay) or parsed.query or parsed.fragment:
        raise ValueError("网关 origin 仅允许根地址或客户端本机会话 relay")
    if parsed.scheme == "http" and parsed.hostname not in ("127.0.0.1", "localhost", "::1"):
        raise ValueError("只有本地测试网关允许 HTTP")
    seconds = int(timeout if timeout is not None else os.environ.get("WENMAI_API_TIMEOUT", "180"))
    if seconds <= 0 or seconds > 600:
        raise ValueError("超时必须为 1–600 秒")
    request_id = uuid.uuid4().hex
    payload = {"jsonrpc": "2.0", "id": request_id, "method": "tools/call",
               "params": {"name": tool, "arguments": arguments}}
    request = Request(origin.rstrip("/") + GATEWAY_PATH, data=json.dumps(payload, ensure_ascii=False).encode(),
                      method="POST", headers={
                          "Content-Type": "application/json", "Accept": "application/json, text/event-stream",
                          "secret-key": key, "User-Agent": "Wenmai-SellerSprite-Skill/2.0",
                      })
    try:
        with build_opener(NoRedirect()).open(request, timeout=seconds) as response:
            result = parse_response(response.read().decode("utf-8"), request_id)
    except HTTPError as exc:
        try:
            text = exc.read().decode("utf-8", errors="replace")
            result = parse_response(text, request_id)
        except OSError:
            result = {"error": {"code": "NETWORK_ERROR", "message": "网关错误响应读取失败；未自动重试"}}
        except (ValueError, json.JSONDecodeError):
            result = {"error": {"code": "HTTP_ERROR", "message": "网关返回非 MCP 错误响应"}}
        result["httpStatus"] = exc.code
    except (URLError, OSError):
        result = {"error": {"code": "NETWORK_ERROR", "message": "网关连接失败或超时；未自动重试"}}
    except (ValueError, UnicodeDecodeError):
        result = {"error": {"code": "INVALID_RESPONSE", "message": "网关未返回有效且匹配本请求的 MCP 响应；未自动重试"}}
    return redact(result, key)


def main():
    key = os.environ.get("WENMAI_API_KEY") or os.environ.get("WENMAI_SECRET_KEY") or ""
    try:
        if len(sys.argv) == 3 and sys.argv[1] in ("--describe", "--describe-full"):
            tool = catalog().get(sys.argv[2])
            if not tool:
                raise ValueError("不支持的卖家精灵 V2 工具")
            preview = tool if sys.argv[1] == "--describe-full" else {
                field: tool[field] for field in ("name", "description", "inputSchema") if field in tool
            }
            print(json.dumps(preview, ensure_ascii=False, separators=(",", ":")))
            return
        if len(sys.argv) != 3:
            raise ValueError("Usage: query.py <V2-tool-name> '<JSON arguments>'；或 --describe/--describe-full <tool>")
        response = call_tool(sys.argv[1], json.loads(sys.argv[2]))
        print(json.dumps(response, ensure_ascii=False, separators=(",", ":")))
        if failed(response):
            sys.exit(1)
    except (ValueError, OSError) as exc:
        print(str(exc).replace(key, "[REDACTED]") if key else str(exc), file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
