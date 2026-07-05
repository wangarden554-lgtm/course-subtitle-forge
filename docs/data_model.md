# Data Model

## Task Key

A task key should be deterministic:

```text
<relative_video_path>#<start_ms>-<end_ms>
```

## Coverage Segment

```json
{
  "video_rel": "01.SubjectA/01.Lesson/09.topic.mp4",
  "start_ms": 120000,
  "end_ms": 180000,
  "source": "official_success",
  "task_key": "01.SubjectA/01.Lesson/09.topic.mp4#120000-180000"
}
```

## Repair Patch

```json
{
  "repair_key": "01.SubjectA/01.Lesson/09.topic.mp4#240000-260000",
  "video_rel": "01.SubjectA/01.Lesson/09.topic.mp4",
  "range_ms": [240000, 260000],
  "status": "REPAIRED_OK",
  "patch_path": "repairs/patches/repair-0001.json"
}
```

## Sync Plan Row

```json
{
  "source": "/path/to/course_root/01.SubjectA/01.Lesson/09.topic.srt",
  "destination": "/Volumes/NAS/Courses/course_root/01.SubjectA/01.Lesson/09.topic.srt",
  "relative_path": "01.SubjectA/01.Lesson/09.topic.srt",
  "action": "REPLACE",
  "reason": "hash differs"
}
```

## Alignment Summary

The alignment summary captures counts, hashes, fallback use, backup roots, and final verification state. See `schemas/alignment_summary.schema.json`.

