#!/usr/bin/env python3
import json
import sys
from pathlib import Path


REQUIRED_PATHS = (
    ("identity", "product_name"),
    ("visual_facts", "shape"),
    ("visual_facts", "colors"),
    ("evidence",),
    ("forbidden_inventions",),
    ("output", "platform"),
    ("output", "dimensions"),
)


def get_path(data, path):
    value = data
    for key in path:
        if not isinstance(value, dict) or key not in value:
            return None
        value = value[key]
    return value


def main():
    if len(sys.argv) != 2:
        print("Usage: validate_product_facts.py <product-facts.json>")
        return 2

    file_path = Path(sys.argv[1])
    try:
        data = json.loads(file_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"INVALID: {exc}")
        return 1

    missing = [".".join(path) for path in REQUIRED_PATHS if get_path(data, path) in (None, "", [])]
    if missing:
        print("NOT READY: missing or empty required facts:")
        for item in missing:
            print(f"- {item}")
        return 1

    print("READY: required product facts are present")
    if data.get("uncertain_facts"):
        print(f"NOTICE: {len(data['uncertain_facts'])} uncertain fact(s) require care")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
