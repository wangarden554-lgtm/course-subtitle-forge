#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence

TIMECODE_RE = re.compile(
    r"^(?P<start>\d{2}:\d{2}:\d{2},\d{3})\s+-->\s+"
    r"(?P<end>\d{2}:\d{2}:\d{2},\d{3})(?P<suffix>.*)$"
)


@dataclass(frozen=True)
class Cue:
    index: str
    start_ms: int
    end_ms: int
    text_lines: tuple[str, ...]
    time_suffix: str = ""


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def parse_timestamp(value: str) -> int:
    match = re.match(r"^(\d{2}):(\d{2}):(\d{2}),(\d{3})$", value)
    if not match:
        raise ValueError(f"invalid SRT timestamp: {value!r}")
    hour, minute, second, millis = (int(part) for part in match.groups())
    return ((hour * 60 + minute) * 60 + second) * 1000 + millis


def format_timestamp(ms: int) -> str:
    if ms < 0:
        raise ValueError("timestamp cannot be negative")
    hour, rem = divmod(int(ms), 3_600_000)
    minute, rem = divmod(rem, 60_000)
    second, millis = divmod(rem, 1000)
    return f"{hour:02d}:{minute:02d}:{second:02d},{millis:03d}"


def _blocks(text: str) -> list[list[str]]:
    normalized = text.replace("\r\n", "\n").replace("\r", "\n").strip("\n")
    if not normalized:
        return []
    return [block.split("\n") for block in re.split(r"\n{2,}", normalized) if block.strip()]


def parse_srt_text(text: str) -> list[Cue]:
    cues: list[Cue] = []
    for block_number, lines in enumerate(_blocks(text), start=1):
        if len(lines) < 2:
            raise ValueError(f"block {block_number} has fewer than two lines")
        match = TIMECODE_RE.match(lines[1])
        if not match:
            raise ValueError(f"block {block_number} has invalid time line")
        cues.append(
            Cue(
                index=lines[0],
                start_ms=parse_timestamp(match.group("start")),
                end_ms=parse_timestamp(match.group("end")),
                text_lines=tuple(lines[2:]),
                time_suffix=match.group("suffix"),
            )
        )
    return cues


def parse_srt(path: Path) -> list[Cue]:
    data = path.read_bytes()
    if data.startswith(b"\xef\xbb\xbf"):
        data = data[3:]
    return parse_srt_text(data.decode("utf-8"))


def render_srt(cues: Sequence[Cue]) -> str:
    parts: list[str] = []
    for cue in cues:
        parts.append(
            "\n".join(
                [
                    cue.index,
                    f"{format_timestamp(cue.start_ms)} --> {format_timestamp(cue.end_ms)}{cue.time_suffix}",
                    *cue.text_lines,
                ]
            )
        )
    return "\n\n".join(parts) + "\n"


def cue_text_hash(cues: Sequence[Cue]) -> str:
    payload: list[str] = []
    for cue in cues:
        payload.append(cue.index)
        payload.append("\x1e")
        payload.extend(cue.text_lines)
        payload.append("\x1f")
    return sha256_text("\n".join(payload))


def body_text_hash(cues: Sequence[Cue]) -> str:
    return sha256_text("\n\n".join("\n".join(cue.text_lines) for cue in cues))


def timeline_hash(cues: Sequence[Cue]) -> str:
    return sha256_text("\n".join(f"{c.index}\t{c.start_ms}\t{c.end_ms}\t{c.time_suffix}" for c in cues))


def validate_timeline(cues: Sequence[Cue], duration_ms: int | None = None) -> list[str]:
    issues: list[str] = []
    previous_end = -1
    for position, cue in enumerate(cues, start=1):
        label = cue.index or str(position)
        if cue.start_ms < 0:
            issues.append(f"cue {label}: negative start")
        if cue.end_ms <= cue.start_ms:
            issues.append(f"cue {label}: non-positive duration")
        if cue.start_ms < previous_end:
            issues.append(f"cue {label}: overlaps or goes backwards")
        if duration_ms is not None and cue.end_ms > duration_ms:
            issues.append(f"cue {label}: beyond video duration")
        previous_end = cue.end_ms
    return issues


def fingerprint(cues: Sequence[Cue]) -> dict[str, object]:
    return {
        "cue_count": len(cues),
        "cue_text_sha256": cue_text_hash(cues),
        "body_text_sha256": body_text_hash(cues),
        "timeline_sha256": timeline_hash(cues),
    }


def assert_text_unchanged(before: Sequence[Cue], after: Sequence[Cue]) -> None:
    if len(before) != len(after):
        raise AssertionError("cue count changed")
    for index, (old, new) in enumerate(zip(before, after), start=1):
        if old.index != new.index:
            raise AssertionError(f"cue {index} index changed")
        if old.text_lines != new.text_lines:
            raise AssertionError(f"cue {index} text changed")


def replace_cue_times(cues: Sequence[Cue], times: Iterable[tuple[int, int]]) -> list[Cue]:
    rendered: list[Cue] = []
    for cue, (start_ms, end_ms) in zip(cues, times):
        rendered.append(
            Cue(
                index=cue.index,
                start_ms=int(start_ms),
                end_ms=int(end_ms),
                text_lines=cue.text_lines,
                time_suffix=cue.time_suffix,
            )
        )
    if len(rendered) != len(cues):
        raise ValueError("time replacement length mismatch")
    assert_text_unchanged(cues, rendered)
    return rendered


def summarize(path: Path, duration_ms: int | None = None) -> dict[str, object]:
    cues = parse_srt(path)
    return {
        "path": str(path),
        **fingerprint(cues),
        "timeline_issues": validate_timeline(cues, duration_ms),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Parse and validate SRT files.")
    parser.add_argument("srt", type=Path)
    parser.add_argument("--duration-ms", type=int)
    args = parser.parse_args()
    print(json.dumps(summarize(args.srt, args.duration_ms), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

