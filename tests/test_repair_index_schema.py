import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from repair_index_schema import validate_repair_index


def test_repair_index_accepts_valid_patch_index():
    errors = validate_repair_index(
        {
            "repairs": [
                {
                    "repair_key": "01.SubjectA/01.Lesson/09.topic.mp4#1000-2000",
                    "video_rel": "01.SubjectA/01.Lesson/09.topic.mp4",
                    "range_ms": [1000, 2000],
                    "status": "REPAIRED_OK",
                    "patch_path": "repairs/patches/repair-0001.json",
                }
            ]
        }
    )
    assert errors == []


def test_repair_index_rejects_path_traversal_and_bad_range():
    errors = validate_repair_index(
        {
            "repairs": [
                {
                    "repair_key": "bad",
                    "video_rel": "../private.mp4",
                    "range_ms": [2000, 1000],
                    "status": "REPAIRED_OK",
                    "patch_path": "../secret.json",
                }
            ]
        }
    )
    assert any("video_rel" in err for err in errors)
    assert any("range_ms" in err for err in errors)
    assert any("patch_path" in err for err in errors)

