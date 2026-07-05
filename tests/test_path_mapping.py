import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from build_sync_plan import build_plan, safe_relative_path


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def test_sync_plan_include_exclude_and_actions(tmp_path):
    local = tmp_path / "local"
    target = tmp_path / "target"
    write(local / "01.SubjectA/00.Intro/01.sample.srt", "intro")
    write(local / "01.SubjectA/01.Lesson/09.sample.srt", "new")
    write(local / "02.SubjectB/01.Lesson/01.sample.srt", "same")
    write(target / "01.SubjectA/01.Lesson/09.sample.srt", "old")
    write(target / "02.SubjectB/01.Lesson/01.sample.srt", "same")

    plan = build_plan(
        local,
        target,
        include=["01.SubjectA", "02.SubjectB"],
        exclude=["00.Intro"],
    )
    actions = {row["relative_path"]: row["action"] for row in plan["rows"]}
    assert "01.SubjectA/00.Intro/01.sample.srt" not in actions
    assert actions["01.SubjectA/01.Lesson/09.sample.srt"] == "REPLACE"
    assert actions["02.SubjectB/01.Lesson/01.sample.srt"] == "UNCHANGED"


def test_safe_relative_path_rejects_escape(tmp_path):
    root = tmp_path / "root"
    root.mkdir()
    outside = tmp_path / "outside.srt"
    outside.write_text("x", encoding="utf-8")
    try:
        safe_relative_path(root, outside)
    except ValueError:
        pass
    else:
        raise AssertionError("path outside root should fail")

