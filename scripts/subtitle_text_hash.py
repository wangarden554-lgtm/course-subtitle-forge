#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

from verify_srt import body_text_hash, cue_text_hash, parse_srt


def text_hashes(path: Path) -> dict[str, object]:
    cues = parse_srt(path)
    return {
        "path": str(path),
        "cue_count": len(cues),
        "cue_text_sha256": cue_text_hash(cues),
        "body_text_sha256": body_text_hash(cues),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute text-only hashes for SRT files.")
    parser.add_argument("srt", type=Path, nargs="+")
    args = parser.parse_args()
    rows = [text_hashes(path) for path in args.srt]
    print(json.dumps(rows, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

