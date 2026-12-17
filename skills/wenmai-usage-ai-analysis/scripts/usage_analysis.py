#!/usr/bin/env python3
"""Call one of six fixed enterprise usage analysis standard API operations."""

import json
import sys

import _wenmai_api


OPERATIONS = {
    "overview": ("usage_analysis_overview", "/usage-analysis/overview"),
    "trend": ("usage_analysis_trend", "/usage-analysis/trend"),
    "task-types": ("usage_analysis_task_types", "/usage-analysis/task-types"),
    "rankings": ("usage_analysis_rankings", "/usage-analysis/rankings"),
    "details": ("usage_analysis_details", "/usage-analysis/details"),
    "dimensions": ("usage_analysis_dimensions", "/usage-analysis/dimensions"),
}


def call_operation(operation: str, params: dict) -> dict:
    if operation not in OPERATIONS:
        raise ValueError("unsupported usage analysis operation")
    api_code, path = OPERATIONS[operation]
    return _wenmai_api.call_standard_api(api_code=api_code, path=path, params=params)


def main() -> None:
    if len(sys.argv) != 2:
        _wenmai_api.die('Usage: usage_analysis.py \'{"operation":"overview","params":{...}}\'')
    try:
        envelope = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        _wenmai_api.die("invalid JSON input")
    if not isinstance(envelope, dict) or set(envelope) != {"operation", "params"}:
        _wenmai_api.die("input must contain only operation and params")
    try:
        result = call_operation(envelope["operation"], envelope["params"])
    except ValueError as exc:
        _wenmai_api.die(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
