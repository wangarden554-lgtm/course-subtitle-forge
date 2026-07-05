import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from verify_srt import assert_text_unchanged, fingerprint, parse_srt_text, replace_cue_times


def test_text_hash_unchanged_after_timing_edit():
    before = parse_srt_text(
        """1
00:00:01,000 --> 00:00:02,000
Keep this text.

2
00:00:03,000 --> 00:00:04,000
Keep this too.
"""
    )
    after = replace_cue_times(before, [(1100, 2100), (3100, 4100)])
    assert_text_unchanged(before, after)
    assert fingerprint(before)["cue_text_sha256"] == fingerprint(after)["cue_text_sha256"]
    assert fingerprint(before)["timeline_sha256"] != fingerprint(after)["timeline_sha256"]


def test_text_change_is_rejected():
    before = parse_srt_text(
        """1
00:00:01,000 --> 00:00:02,000
Original text.
"""
    )
    after = parse_srt_text(
        """1
00:00:01,000 --> 00:00:02,000
Changed text.
"""
    )
    try:
        assert_text_unchanged(before, after)
    except AssertionError as exc:
        assert "text changed" in str(exc)
    else:
        raise AssertionError("text mutation should fail")

