#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

COMPLETE = "COMPLETE"
COMPLETE_WITH_REPAIR = "COMPLETE_WITH_REPAIR"
UNRESOLVED_GAP = "UNRESOLVED_GAP"
UNRESOLVED_CONTENT_FAILURE = "UNRESOLVED_CONTENT_FAILURE"
REQUIRES_REVIEW = "REQUIRES_REVIEW"
NOT_READY = "NOT_READY"
EXCLUDED_BY_USER = "EXCLUDED_BY_USER"


def merge_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if not ranges:
        return []
    merged = [tuple(sorted(ranges)[0])]
    for start, end in sorted(ranges)[1:]:
        last_start, last_end = merged[-1]
        if start <= last_end:
            merged[-1] = (last_start, max(last_end, end))
        else:
            merged.append((start, end))
    return merged


def find_gaps(duration_ms: int, covered: list[tuple[int, int]]) -> list[tuple[int, int]]:
    gaps: list[tuple[int, int]] = []
    cursor = 0
    for start, end in merge_ranges(covered):
        if start > cursor:
            gaps.append((cursor, start))
        cursor = max(cursor, end)
    if cursor < duration_ms:
        gaps.append((cursor, duration_ms))
    return gaps


def classify_video(video: dict[str, object], segments: list[dict[str, object]]) -> dict[str, object]:
    if video.get("excluded"):
        return {"video_rel": video["video_rel"], "status": EXCLUDED_BY_USER, "gaps": []}
    duration_ms = int(video["duration_ms"])
    covered: list[tuple[int, int]] = []
    repair_used = False
    review = False
    content_failure = False
    for segment in segments:
        source = str(segment.get("source", ""))
        status = str(segment.get("status", ""))
        if status in {"FAILED_CONTENT", "CONTENT_FAILURE"}:
            content_failure = True
            continue
        if status in {"REQUIRES_REVIEW", "NEEDS_BOUNDARY_REVIEW"}:
            review = True
        if source in {"repair_patch", "final_gap_repair"}:
            repair_used = True
        covered.append((int(segment["start_ms"]), int(segment["end_ms"])))
    gaps = find_gaps(duration_ms, covered)
    if gaps:
        status = UNRESOLVED_CONTENT_FAILURE if content_failure else UNRESOLVED_GAP
    elif review:
        status = REQUIRES_REVIEW
    elif repair_used:
        status = COMPLETE_WITH_REPAIR
    elif covered:
        status = COMPLETE
    else:
        status = NOT_READY
    return {"video_rel": video["video_rel"], "status": status, "gaps": gaps}


def audit(inventory: list[dict[str, object]], segments: list[dict[str, object]]) -> dict[str, object]:
    by_video: dict[str, list[dict[str, object]]] = {}
    for segment in segments:
        by_video.setdefault(str(segment["video_rel"]), []).append(segment)
    rows = [classify_video(video, by_video.get(str(video["video_rel"]), [])) for video in inventory]
    counts: dict[str, int] = {}
    for row in rows:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    return {"counts": counts, "videos": rows}


def main() -> int:
    parser = argparse.ArgumentParser(description="Reconstruct coverage from normalized segment records.")
    parser.add_argument("--inventory", type=Path, required=True)
    parser.add_argument("--segments", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    inventory = json.loads(args.inventory.read_text(encoding="utf-8"))
    segments = json.loads(args.segments.read_text(encoding="utf-8"))
    report = audit(inventory, segments)
    text = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

