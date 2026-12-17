#!/usr/bin/env python3
"""Call Wenmai Patent Risk Inspection standard API (/wmapi/v1/patent/inspect)."""

import json

from _wenmai_api import call_standard_api, die, load_params

ENDPOINT_PATH = "/patent/inspect"
ALLOWED_FIELDS = frozenset({"title", "bullet_points"})
SAMPLE_PARAMS = {
    "title": "Double Wall Glass Dessert Cups, 8oz Insulated Borosilicate Bowls, Set of 4",
    "bullet_points": [
        "DOUBLE-LAYER INSULATION keeps desserts cold longer",
        "BOROSILICATE GLASS resists thermal shock",
        "8OZ CAPACITY ideal for ice cream and parfait",
        "DISHWASHER SAFE for easy cleanup",
        "SET OF 4 for entertaining guests",
    ],
}


def validate_patent_params(params: dict) -> dict:
    unknown = sorted(set(params.keys()) - ALLOWED_FIELDS)
    if unknown:
        die("Unsupported parameter(s): " + ", ".join(unknown))

    title = params.get("title")
    if not isinstance(title, str) or not title.strip():
        die("Missing or invalid required parameter: title (non-empty string, 1-500 chars).")
    if len(title) > 500:
        die(f"Invalid parameter: title length {len(title)} exceeds maximum 500 characters.")

    bullet_points = params.get("bullet_points")
    if not isinstance(bullet_points, list) or len(bullet_points) == 0:
        die("Missing or invalid required parameter: bullet_points (array of 1-5 strings).")
    if len(bullet_points) > 5:
        die(f"Invalid parameter: bullet_points has {len(bullet_points)} items; maximum is 5.")
    if any(not isinstance(item, str) for item in bullet_points):
        die("Invalid parameter: every item in bullet_points must be a string.")
    if not any(item.strip() for item in bullet_points):
        die("Invalid parameter: bullet_points must contain at least 1 non-empty string.")

    return {"title": title, "bullet_points": bullet_points}


def main() -> None:
    raw_params = load_params("inspect_patent.py", SAMPLE_PARAMS)
    params = validate_patent_params(raw_params)
    result = call_standard_api(params=params, path=ENDPOINT_PATH)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
