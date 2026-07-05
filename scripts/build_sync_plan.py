#!/usr/bin/env python3
from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
from pathlib import Path, PurePosixPath


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_relative_path(root: Path, path: Path) -> PurePosixPath:
    rel = path.resolve().relative_to(root.resolve())
    if any(part == ".." for part in rel.parts):
        raise ValueError(f"path traversal detected: {path}")
    return PurePosixPath(rel.as_posix())


def matches_any(value: str, patterns: list[str]) -> bool:
    return any(fnmatch.fnmatch(value, pattern) or pattern in value for pattern in patterns)


def iter_selected_srt(
    local_root: Path,
    include: list[str],
    exclude: list[str],
    start_after: str | None = None,
) -> list[PurePosixPath]:
    rows: list[PurePosixPath] = []
    for path in sorted(local_root.rglob("*.srt")):
        rel = safe_relative_path(local_root, path)
        rel_text = rel.as_posix()
        if include and not matches_any(rel_text, include):
            continue
        if exclude and matches_any(rel_text, exclude):
            continue
        if start_after and rel_text <= start_after:
            continue
        rows.append(rel)
    return rows


def build_plan(
    local_root: Path,
    target_root: Path,
    include: list[str] | None = None,
    exclude: list[str] | None = None,
    start_after: str | None = None,
) -> dict[str, object]:
    include = include or []
    exclude = exclude or []
    plan_rows = []
    for rel in iter_selected_srt(local_root, include, exclude, start_after):
        source = local_root / rel
        destination = target_root / rel
        if not source.exists():
            action = "ERROR"
            reason = "source missing"
            source_sha = None
            dest_sha = None
        else:
            source_sha = sha256_file(source)
            if not destination.exists():
                action = "CREATE"
                reason = "destination missing"
                dest_sha = None
            else:
                dest_sha = sha256_file(destination)
                if source_sha == dest_sha:
                    action = "UNCHANGED"
                    reason = "hash match"
                else:
                    action = "REPLACE"
                    reason = "hash differs"
        plan_rows.append(
            {
                "relative_path": rel.as_posix(),
                "source": str(source),
                "destination": str(destination),
                "action": action,
                "reason": reason,
                "source_sha256": source_sha,
                "destination_sha256": dest_sha,
            }
        )
    counts: dict[str, int] = {}
    for row in plan_rows:
        counts[row["action"]] = counts.get(row["action"], 0) + 1
    return {"source_root": str(local_root), "target_root": str(target_root), "counts": counts, "rows": plan_rows}


def main() -> int:
    parser = argparse.ArgumentParser(description="Build a dry-run SRT sync plan.")
    parser.add_argument("--local-root", type=Path, required=True)
    parser.add_argument("--target-root", type=Path, required=True)
    parser.add_argument("--include", action="append", default=[])
    parser.add_argument("--exclude", action="append", default=[])
    parser.add_argument("--start-after")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    plan = build_plan(args.local_root, args.target_root, args.include, args.exclude, args.start_after)
    text = json.dumps(plan, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

