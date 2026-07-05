# Example Targeted Repair Report

## Summary

| Metric | Value |
| --- | ---: |
| Requested ranges | 3 |
| Repaired ranges | 2 |
| Needs review | 1 |
| Failed ranges | 0 |

## Repaired Patches

| Repair Key | Status | Patch |
| --- | --- | --- |
| `01.SubjectA/03.Lesson/04.topic.mp4#720000-765000` | REPAIRED_OK | `repairs/patches/repair-0001.json` |
| `02.SubjectB/01.Lesson/02.topic.mp4#180000-210000` | REPAIRED_OK | `repairs/patches/repair-0002.json` |

## Review Items

| Repair Key | Reason |
| --- | --- |
| `01.SubjectA/04.Lesson/01.topic.mp4#300000-330000` | Boundary needs manual-safe review |

Repair files are patches, not full transcripts.

