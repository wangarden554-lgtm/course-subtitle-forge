import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from hash_manifest import build_manifest


def test_hash_manifest_for_directory(tmp_path):
    root = tmp_path / "files"
    root.mkdir()
    (root / "a.txt").write_text("alpha", encoding="utf-8")
    (root / "b.txt").write_text("beta", encoding="utf-8")
    manifest = build_manifest([root], root=root)
    assert manifest["file_count"] == 2
    paths = {row["path"] for row in manifest["files"]}
    assert paths == {"a.txt", "b.txt"}
    assert all(len(row["sha256"]) == 64 for row in manifest["files"])

