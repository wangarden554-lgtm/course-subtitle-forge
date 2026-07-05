#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import PurePosixPath
from pathlib import Path

VALID_STATUSES = {"REPAIRED_OK", "NEEDS_BOUNDARY_REVIEW", "FAILED", "SKIPPED_SILENCE"}


def has_path_traversal(value: str) -> bool:
    return any(part == ".." for part in PurePosixPath(value).parts)


def validate_repair_index(data: dict[str, object]) -> list[str]:
    errors: list[str] = []
    repairs = data.get("repairs")
    if not isinstance(repairs, list):
        return ["repairs must be a list"]
    seen: set[str] = set()
    for idx, row in enumerate(repairs):
        if not isinstance(row, dict):
            errors.append(f"repairs[{idx}] must be an object")
            continue
        key = row.get("repair_key")
        if not isinstance(key, str) or not key:
            errors.append(f"repairs[{idx}].repair_key is required")
        elif key in seen:
            errors.append(f"duplicate repair_key: {key}")
        else:
            seen.add(key)
        video_rel = row.get("video_rel")
        if not isinstance(video_rel, str) or has_path_traversal(video_rel):
            errors.append(f"repairs[{idx}].video_rel is invalid")
        range_ms = row.get("range_ms")
        if (
            not isinstance(range_ms, list)
            or len(range_ms) != 2
            or not all(isinstance(value, int) for value in range_ms)
            or range_ms[0] < 0
            or range_ms[1] <= range_ms[0]
        ):
            errors.append(f"repairs[{idx}].range_ms is invalid")
        status = row.get("status")
        if status not in VALID_STATUSES:
            errors.append(f"repairs[{idx}].status is invalid")
        patch_path = row.get("patch_path")
        if patch_path is not None and (not isinstance(patch_path, str) or has_path_traversal(patch_path)):
            errors.append(f"repairs[{idx}].patch_path is invalid")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate repair_index JSON.")
    parser.add_argument("repair_index", type=Path)
    args = parser.parse_args()
    data = json.loads(args.repair_index.read_text(encoding="utf-8"))
    errors = validate_repair_index(data)
    print(json.dumps({"valid": not errors, "errors": errors}, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())

