# Pipeline Overview Prompt

> 新制作可观看字幕时，优先采用 [Whisper + MiMo 单视频流程](../docs/watchable-subtitle-workflow.md) 及 [执行提示词](../prompts/09_watchable_subtitle_production.md)。本文件以下保留原有批处理/同步流程，不是新路线的必经步骤。

## Task Goal

Turn an authorized course video directory into verified final SRT subtitles using a resumable, auditable pipeline.

## Inputs

- Project root: `/path/to/project`
- Course root: `/path/to/course_root`
- Optional NAS root: `/Volumes/NAS/Courses/course_root`
- Config: `/path/to/project/config.yaml`

## Outputs

- `state/progress.json`
- `state/completed.jsonl`
- `reports/alignment_summary.md`
- `reports/final_verification.md`

## Forbidden

- Do not modify video files.
- Do not commit raw ASR responses.
- Do not write secrets to logs.
- Do not replace subtitles without plan, backup, and hash verification.

## Read-Only Checks

1. Inventory videos and existing SRT files.
2. Resolve include/exclude rules.
3. Verify write roots and available disk.
4. Detect existing state and resume points.

## Execution Steps

1. Batch ASR.
2. Retry transport failures.
3. Rebuild full coverage from every success and repair source.
4. Repair only true gaps.
5. Edit subtitles only after complete coverage.
6. Sync final SRT files.
7. Force-align final text.
8. Verify local and destination files.

## Resumability

Every task writes stable task-key state. Never rerun completed chunks unless the input hash changed.

## Acceptance Criteria

- All included videos have final SRT files.
- Coverage has no unresolved gaps.
- Text hashes match where text immutability is required.
- Destination hashes match source hashes.

## Final Report Format

Report counts, changed files, backup roots, unresolved items, skipped scope, and verification paths.

