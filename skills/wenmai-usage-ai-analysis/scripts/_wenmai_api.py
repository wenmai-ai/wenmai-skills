#!/usr/bin/env python3
"""Fixed, redacted standard API helper for the self-contained Skill."""

import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

DEFAULT_ORIGIN = "https://all-api.wenmai-ai.com"
DEFAULT_BASE_PATH = "/wmapi/v1"
PERMISSION_DENIED_CODE = "AUTH_003"
PERMISSION_DENIED_MESSAGE = "当前账号没有使用数据 AI 分析权限，请联系企业管理员开启"


def die(message: str, code: int = 1) -> None:
    print(message, file=sys.stderr)
    raise SystemExit(code)


def require_api_key() -> str:
    key = os.environ.get("WENMAI_API_KEY") or os.environ.get("WENMAI_SECRET_KEY")
    if not key:
        die("缺少 WENMAI_API_KEY。请通过安全环境变量设置 secret-key。", 2)
    return key


def read_timeout() -> int:
    raw = os.environ.get("WENMAI_API_TIMEOUT", "120")
    try:
        timeout = int(raw)
    except ValueError:
        die("WENMAI_API_TIMEOUT must be an integer number of seconds.")
    if timeout <= 0:
        die("WENMAI_API_TIMEOUT must be greater than 0.")
    return timeout


def build_url(path):
    return (
        f"{(os.environ.get('WENMAI_API_ORIGIN') or os.environ.get('WENMAI_GATEWAY_ORIGIN', DEFAULT_ORIGIN)).rstrip('/')}"
        f"{DEFAULT_BASE_PATH}{path}"
    )


def _sanitize(result: dict) -> dict:
    if not isinstance(result.get("code"), str) or not result["code"].strip() or result["code"] == "OK":
        return _invalid_response()
    if result["code"] == PERMISSION_DENIED_CODE:
        safe = {"code": PERMISSION_DENIED_CODE, "message": PERMISSION_DENIED_MESSAGE}
        if isinstance(result.get("requestId"), str):
            safe["requestId"] = result["requestId"]
        return safe
    safe = {
        name: result[name]
        for name in ("code", "message", "requestId")
        if isinstance(result.get(name), str)
    }
    return safe or _invalid_response()


def _invalid_response() -> dict:
    return {"code": "INVALID_RESPONSE", "message": "invalid gateway response"}


def _matches_type(value, field_type) -> bool:
    if field_type == "boolean":
        return type(value) is bool
    if field_type == "integer":
        return type(value) is int
    if field_type == "number":
        return type(value) in (int, float)
    if field_type == "string":
        return isinstance(value, str)
    if field_type == "nullable-integer":
        return value is None or type(value) is int
    if field_type == "nullable-string":
        return value is None or isinstance(value, str)
    if field_type == "nullable-integer-array":
        return value is None or (isinstance(value, list) and all(type(item) is int for item in value))
    return False


def _project_object(value, fields):
    if not isinstance(value, dict):
        return None
    projected = {}
    for name, field_type in fields:
        if name not in value:
            return None
        item = value[name]
        if not _matches_type(item, field_type):
            return None
        projected[name] = item
    return projected


def _project_array(value, fields):
    if not isinstance(value, list):
        return None
    projected = []
    for item in value:
        projected_item = _project_object(item, fields)
        if projected_item is None:
            return None
        projected.append(projected_item)
    return projected


def _project_availability(value):
    projected = _project_object(value, (
        ("status", "string"),
        ("requestedStartDate", "string"),
        ("requestedEndDateExclusive", "string"),
        ("coveredThroughDate", "nullable-string"),
        ("observedStartDate", "nullable-string"),
        ("observedEndDate", "nullable-string"),
        ("message", "string"),
    ))
    if projected is None or projected["status"] not in {"SUFFICIENT", "PARTIAL", "EMPTY"}:
        return None
    return projected


def _project_success_data(api_code, data):
    overview_fields = (
        ("usageCount", "integer"), ("usageUserCount", "integer"), ("eligibleUserCount", "integer"),
        ("penetrationRate", "number"), ("averageUsagePerUser", "number"), ("abnormalUsageCount", "integer"),
        ("enterprisePoints", "integer"), ("personalPoints", "integer"), ("totalPoints", "integer"),
        ("eligibilityComplete", "boolean"),
    )
    trend_fields = (
        ("bucketStart", "string"), ("usageCount", "integer"), ("usageUserCount", "integer"),
        ("eligibleUserCount", "integer"), ("penetrationRate", "number"), ("totalPoints", "integer"),
    )
    task_type_fields = (
        ("taskType", "string"), ("displayName", "string"), ("usageCount", "integer"), ("ratio", "number"),
        ("usageUserCount", "integer"), ("usageUserRatio", "number"), ("totalPoints", "integer"),
        ("totalPointsRatio", "number"),
    )
    ranking_fields = (
        ("dimensionId", "nullable-integer"), ("currentName", "nullable-string"), ("deleted", "boolean"),
        ("usageCount", "integer"), ("usageUserCount", "integer"), ("eligibleUserCount", "integer"),
        ("totalPoints", "integer"),
    )
    detail_fields = (
        ("eventKey", "nullable-string"), ("sourceSystem", "nullable-string"), ("sessionId", "nullable-string"),
        ("requestId", "nullable-string"), ("userId", "nullable-integer"), ("memberName", "nullable-string"),
        ("eventTime", "nullable-string"), ("taskType", "nullable-string"), ("eventType", "nullable-string"),
        ("modelCode", "nullable-string"), ("targetCode", "nullable-string"), ("enterprisePoints", "integer"),
        ("personalPoints", "integer"), ("totalPoints", "integer"), ("eventStatus", "nullable-string"),
        ("settlementStatus", "nullable-string"), ("deptIds", "nullable-integer-array"),
        ("userGroupIds", "nullable-integer-array"),
    )
    if api_code == "usage_analysis_overview":
        return _project_object(data, overview_fields)
    if api_code == "usage_analysis_trend":
        return _project_array(data, trend_fields)
    if api_code == "usage_analysis_task_types":
        return _project_array(data, task_type_fields)
    if api_code == "usage_analysis_rankings":
        return _project_array(data, ranking_fields)
    if api_code == "usage_analysis_details":
        summary = _project_object(data.get("summary") if isinstance(data, dict) else None, (
            ("rangeStart", "string"), ("rangeEndExclusive", "string"), ("totalPoints", "integer"),
        ))
        items = _project_array(data.get("items") if isinstance(data, dict) else None, detail_fields)
        root = _project_object(data, (
            ("total", "integer"), ("page", "integer"), ("pageSize", "integer"),
        ))
        if root is None or summary is None or items is None:
            return None
        return {"items": items, **root, "summary": summary}
    items = _project_array(data.get("items") if isinstance(data, dict) else None, (
        ("id", "nullable-integer"), ("name", "nullable-string"), ("deleted", "boolean"),
    ))
    root = _project_object(data, (
        ("total", "integer"), ("page", "integer"), ("pageSize", "integer"), ("hasMore", "boolean"),
    ))
    if root is None or items is None:
        return None
    return {"items": items, **root}


def call_standard_api(*, api_code, path, params) -> dict:
    if not isinstance(params, dict):
        die("parameters must be a JSON object")
    if (api_code, path) not in (
        ("usage_analysis_overview", "/usage-analysis/overview"),
        ("usage_analysis_trend", "/usage-analysis/trend"),
        ("usage_analysis_task_types", "/usage-analysis/task-types"),
        ("usage_analysis_rankings", "/usage-analysis/rankings"),
        ("usage_analysis_details", "/usage-analysis/details"),
        ("usage_analysis_dimensions", "/usage-analysis/dimensions"),
    ):
        die("unsupported usage analysis operation")
    api_key = require_api_key()
    try:
        request = Request(
            build_url(path),
            data=json.dumps(params, ensure_ascii=False).encode("utf-8"),
            method="POST",
            headers={"Content-Type": "application/json", "secret-key": api_key},
        )
        with urlopen(request, timeout=read_timeout()) as response:
            try:
                result = json.loads(response.read().decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                die("non-JSON response from gateway")
    except HTTPError as error:
        die(f"HTTP {error.code}")
    except URLError:
        die("transport error")
    except TimeoutError:
        die("transport error")
    except Exception:
        die("response error")
    if not isinstance(result, dict):
        return _invalid_response()
    if result.get("code") != "OK":
        if not isinstance(result.get("code"), str) or not result["code"].strip():
            return _invalid_response()
        return _sanitize(result)
    payload = result.get("data")
    availability = None
    if isinstance(payload, dict) and ("result" in payload or "availability" in payload):
        if set(payload) != {"result", "availability"}:
            return _invalid_response()
        availability = _project_availability(payload.get("availability"))
        if availability is None:
            return _invalid_response()
        payload = payload.get("result")
    data = _project_success_data(api_code, payload)
    if data is None:
        return _invalid_response()
    if availability is not None:
        return {"code": "OK", "data": data, "availability": availability}
    return {"code": "OK", "data": data}
