#!/usr/bin/env python3
"""Call one fixed Wenmai standard API endpoint for a self-contained Skill."""

from __future__ import annotations

import json
import os
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

DEFAULT_ORIGIN = "https://all-api.wenmai-ai.com"
BASE_PATH = "/wmapi/v1"
PERSONAL_CENTER_URL = "https://agent.wenmai-ai.com/"


def die(message: str, code: int = 1) -> None:
    print(message, file=sys.stderr)
    raise SystemExit(code)


def load_params(script_name: str, sample_params: dict) -> dict:
    if len(sys.argv) != 2:
        example = json.dumps(sample_params, ensure_ascii=False)
        die(f"Usage: {script_name} '<JSON parameters>'\nExample: {script_name} '{example}'")
    try:
        params = json.loads(sys.argv[1])
    except json.JSONDecodeError as exc:
        die(f"Invalid JSON parameters at line {exc.lineno}, column {exc.colno}.", code=2)
    if not isinstance(params, dict):
        die("Parameters must be a JSON object.", code=2)
    return params


def require_api_key() -> str:
    key = os.environ.get("WENMAI_API_KEY") or os.environ.get("WENMAI_SECRET_KEY")
    if not key:
        die(
            "缺少 WENMAI_API_KEY（也兼容 WENMAI_SECRET_KEY）。请在 "
            + PERSONAL_CENTER_URL
            + " 获取 secret-key；额度不足时在同一入口充值。",
            code=2,
        )
    return key


def _field_value(params: dict, dotted_path: str):
    current = params
    for part in dotted_path.split("."):
        if not isinstance(current, dict) or part not in current:
            return None
        current = current[part]
    return current


def _matches_type(value, expected: str) -> bool:
    if "|" in expected:
        return any(_matches_type(value, item) for item in expected.split("|"))
    expected_types = {
        "string": str,
        "integer": int,
        "boolean": bool,
        "number": (int, float),
        "object": dict,
        "array": list,
    }
    target = expected_types.get(expected)
    if target is None:
        die(f"Unsupported validation type: {expected}", code=2)
    if expected in ("integer", "number") and isinstance(value, bool):
        return False
    return isinstance(value, target)


def validate_params(params: dict, required_fields: list[str], validation_rules: dict | None = None) -> None:
    missing = [name for name in required_fields if _field_value(params, name) in (None, "", [])]
    if missing:
        die("Missing required parameter(s): " + ", ".join(missing), code=2)

    rules = validation_rules or {}
    allowed_fields = set(rules.get("types", {}))
    unexpected = sorted(set(params) - allowed_fields) if allowed_fields else []
    if unexpected:
        die("Unexpected parameter(s): " + ", ".join(unexpected), code=2)

    for name, expected in rules.get("types", {}).items():
        value = _field_value(params, name)
        if value is not None and not _matches_type(value, expected):
            die(f"Invalid type for {name}: expected {expected}.", code=2)

    for name, allowed_values in rules.get("enums", {}).items():
        value = _field_value(params, name)
        if value is not None and not any(type(value) is type(item) and value == item for item in allowed_values):
            allowed = ", ".join(repr(item) for item in allowed_values)
            die(f"Invalid value for {name}: {value!r}; allowed: {allowed}.", code=2)

    for name, maximum in rules.get("maximums", {}).items():
        value = _field_value(params, name)
        if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or value > maximum):
            die(f"Invalid value for {name}: must be at most {maximum}.", code=2)

    for name, minimum in rules.get("minimums", {}).items():
        value = _field_value(params, name)
        if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or value < minimum):
            die(f"Invalid value for {name}: must be at least {minimum}.", code=2)


def read_timeout() -> int:
    raw = os.environ.get("WENMAI_API_TIMEOUT", "120")
    try:
        timeout = int(raw)
    except ValueError:
        die("WENMAI_API_TIMEOUT must be an integer number of seconds.", code=2)
    if timeout <= 0:
        die("WENMAI_API_TIMEOUT must be greater than 0.", code=2)
    return timeout


def build_url(path: str) -> str:
    origin = (os.environ.get("WENMAI_API_ORIGIN") or os.environ.get("WENMAI_GATEWAY_ORIGIN", DEFAULT_ORIGIN)).rstrip("/")
    if not origin.startswith(("https://", "http://")):
        die("WENMAI_API_ORIGIN must be an HTTP(S) origin.", code=2)
    return f"{origin}{BASE_PATH}/{path.strip('/')}"


def _sanitize(value: object, api_key: str) -> str:
    text = str(value).replace(api_key, "[REDACTED]")
    text = re.sub(
        r'''(?i)(["'](?:secret-key|authorization)["']\s*:\s*["'])(?:bearer\s+|basic\s+)?[^"']*(["'])''',
        r"\1[REDACTED]\2",
        text,
    )
    text = re.sub(
        r"(?i)((?:secret-key|authorization)\s*[:=]\s*)(?:bearer\s+|basic\s+)?[^\s,;}\]]+",
        r"\1[REDACTED]",
        text,
    )
    return text[:500]


def call_standard_api(
    *,
    params: dict,
    path: str,
    required_fields: list[str],
    validation_rules: dict | None = None,
) -> dict:
    validate_params(params, required_fields, validation_rules)
    api_key = require_api_key()
    request = Request(
        build_url(path),
        data=json.dumps(params, ensure_ascii=False).encode("utf-8"),
        method="POST",
        headers={"Content-Type": "application/json", "secret-key": api_key, "User-Agent": "Wenmai-AI-Skill/1.0"},
    )
    try:
        with urlopen(request, timeout=read_timeout()) as response:
            raw_body = response.read()
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace") if exc.fp else exc.reason
        die(f"Wenmai API HTTP {exc.code}: {_sanitize(detail, api_key)}")
    except URLError as exc:
        die(f"Wenmai API connection failed: {_sanitize(exc.reason, api_key)}")
    except TimeoutError:
        die("Wenmai API request timed out; check WENMAI_API_TIMEOUT and retry.")
    try:
        body = raw_body.decode("utf-8")
    except UnicodeDecodeError:
        die("Wenmai API returned a non-JSON response; no response body was logged.")
    try:
        result = json.loads(body)
    except json.JSONDecodeError:
        die("Wenmai API returned a non-JSON response; no response body was logged.")
    if not isinstance(result, dict):
        die("Wenmai API returned JSON with an unexpected top-level type.")
    return result


def run_api(
    *,
    script_name: str,
    path: str,
    required_fields: list[str],
    sample_params: dict,
    validation_rules: dict | None = None,
) -> None:
    params = load_params(script_name, sample_params)
    result = call_standard_api(
        params=params,
        path=path,
        required_fields=required_fields,
        validation_rules=validation_rules,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
