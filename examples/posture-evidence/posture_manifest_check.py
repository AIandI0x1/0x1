#!/usr/bin/env python3
"""Check only the structure of a public 0x1 posture evidence manifest.

No command in the manifest is executed or authenticated.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REQUIRED_FIELDS = ("claim", "command", "output")


def validate_manifest(value: object) -> list[str]:
    """Return structural errors only; never execute or authenticate evidence."""
    if not isinstance(value, dict):
        return ["top-level JSON value must be an object"]

    errors: list[str] = []
    for field in REQUIRED_FIELDS:
        item = value.get(field)
        if not isinstance(item, str):
            errors.append(f"{field} must be a string")
        elif not item.strip():
            errors.append(f"{field} must be non-empty text")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check non-empty claim, command, and output text in a JSON file."
    )
    parser.add_argument("manifest", type=Path, help="JSON file to inspect; it is read only")
    args = parser.parse_args(argv)

    try:
        with args.manifest.open("r", encoding="utf-8") as handle:
            manifest = json.load(handle)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"INCOMPLETE: cannot read a JSON manifest: {exc}", file=sys.stderr)
        return 1

    errors = validate_manifest(manifest)
    if errors:
        for error in errors:
            print(f"INCOMPLETE: {error}", file=sys.stderr)
        print("No command executed; this check does not authenticate evidence.", file=sys.stderr)
        return 1

    print("STRUCTURE COMPLETE: claim, command, and output are non-empty strings.")
    print("No command executed. This does not authenticate output or establish claim truth.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
