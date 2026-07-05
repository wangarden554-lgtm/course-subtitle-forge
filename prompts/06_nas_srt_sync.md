# NAS SRT Sync Prompt

## Task Goal

Sync final SRT files to a mounted NAS or destination tree safely.

## Inputs

- Local final SRT root: `/path/to/course_root`
- Destination root: `/Volumes/NAS/Courses/course_root`
- Include/exclude rules
- Optional previous sync manifest

## Outputs

- `state/sync_plan.json`
- `reports/sync_plan.md`
- `state/nas_alignment_sync_result.json`

## Forbidden

- Do not use `rsync --delete`.
- Do not modify videos.
- Do not write before a plan is reviewed.
- Do not guess destination when multiple mounts match.
- Do not copy model caches, temporary audio, or raw responses.

## Read-Only Checks

1. Resolve exactly one destination root.
2. Build source-to-destination mapping.
3. Compute SHA-256 for existing source and destination SRT files.
4. Classify each item as `CREATE`, `REPLACE`, `UNCHANGED`, or `ERROR`.

## Execution Steps

1. Generate sync plan.
2. Verify selected count and `ERROR=0`.
3. Back up destination files that will be replaced.
4. Write temporary destination files.
5. Verify temp hash equals source hash.
6. Atomically rename temp files.
7. Re-read destination and verify hash.

## Resumability

Append per-file progress rows. Skip verified identical destinations on rerun.

## Acceptance Criteria

- Source and destination SRT hashes match.
- Backup count equals replace count.
- No video files are modified.
- No temp files remain.

## Final Report Format

Report create/replace/unchanged/error counts, backup root, verified count, and destination root.

