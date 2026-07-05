import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from verify_srt import fingerprint, parse_srt_text, validate_timeline


SAMPLE = """1
00:00:01,000 --> 00:00:02,000
Hello world.

2
00:00:02,200 --> 00:00:03,500
Second cue.
"""


def test_parse_srt_text_and_fingerprint():
    cues = parse_srt_text(SAMPLE)
    assert len(cues) == 2
    assert cues[0].start_ms == 1000
    assert cues[1].end_ms == 3500
    fp = fingerprint(cues)
    assert fp["cue_count"] == 2
    assert len(fp["cue_text_sha256"]) == 64
    assert len(fp["timeline_sha256"]) == 64


def test_validate_timeline_detects_overlap():
    cues = parse_srt_text(
        """1
00:00:01,000 --> 00:00:03,000
A

2
00:00:02,900 --> 00:00:04,000
B
"""
    )
    assert validate_timeline(cues) == ["cue 2: overlaps or goes backwards"]

