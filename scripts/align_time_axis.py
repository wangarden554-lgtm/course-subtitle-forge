#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

from verify_srt import assert_text_unchanged, fingerprint, parse_srt, render_srt, replace_cue_times, validate_timeline


def load_times(path: Path) -> list[tuple[int, int]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return [(int(row["start_ms"]), int(row["end_ms"])) for row in data["cues"]]


def apply_candidate_times(source_srt: Path, times_json: Path, output_srt: Path, duration_ms: int | None = None) -> dict[str, object]:
    source_cues = parse_srt(source_srt)
    candidate = replace_cue_times(source_cues, load_times(times_json))
    assert_text_unchanged(source_cues, candidate)
    issues = validate_timeline(candidate, duration_ms)
    if issues:
        raise ValueError(f"candidate timeline issues: {issues[:3]}")
    output_srt.parent.mkdir(parents=True, exist_ok=True)
    output_srt.write_text(render_srt(candidate), encoding="utf-8")
    return {
        "source": str(source_srt),
        "output": str(output_srt),
        "input_fingerprint": fingerprint(source_cues),
        "output_fingerprint": fingerprint(candidate),
        "text_preserved": True,
        "timeline_issues": issues,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Forced-alignment skeleton that applies verified candidate times.")
    parser.add_argument("--source-srt", type=Path, required=True)
    parser.add_argument("--times-json", type=Path, required=True)
    parser.add_argument("--output-srt", type=Path, required=True)
    parser.add_argument("--duration-ms", type=int)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    report = apply_candidate_times(args.source_srt, args.times_json, args.output_srt, args.duration_ms)
    text = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(text, encoding="utf-8")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

