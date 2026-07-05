#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def iter_files(paths: list[Path]) -> list[Path]:
    files: list[Path] = []
    for path in paths:
        if path.is_dir():
            files.extend(p for p in path.rglob("*") if p.is_file())
        elif path.is_file():
            files.append(path)
        else:
            raise FileNotFoundError(path)
    return sorted(files)


def build_manifest(paths: list[Path], root: Path | None = None) -> dict[str, object]:
    rows = []
    for path in iter_files(paths):
        rel = path.relative_to(root).as_posix() if root else path.as_posix()
        rows.append({"path": rel, "sha256": sha256_file(path), "size": path.stat().st_size})
    return {"file_count": len(rows), "files": rows}


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a SHA-256 manifest.")
    parser.add_argument("paths", type=Path, nargs="+")
    parser.add_argument("--root", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    manifest = build_manifest(args.paths, args.root)
    text = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

