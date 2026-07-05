# Targeted Gap Repair Prompt

## Task Goal

Repair only verified transcript gaps from `coverage_audit.json`.

## Inputs

- `state/coverage_audit.json`
- Course video root
- Repair output root
- Optional ASR provider settings

## Outputs

- `state/repair_index.json`
- `reports/example_targeted_repair.md`
- Repair patch files under a separate repair directory

## Forbidden

- Do not modify official ASR state.
- Do not rerun whole videos for small gaps.
- Do not retry paid requests indefinitely.
- Do not overwrite full transcripts with repair snippets.
- Do not include raw paid-provider responses in the repository.

## Read-Only Checks

1. Read unresolved absolute intervals from audit JSON.
2. Verify video file exists and duration covers the interval.
3. Measure silence and audio energy around the gap.
4. Select a small sample before bulk repair when using a paid backend.

## Execution Steps

1. Extract gap audio with small left/right context.
2. Run local silence/VAD checks.
3. Run sample ASR probe.
4. Repair each gap as a patch with range metadata.
5. Validate patch text is non-empty and aligned to requested interval.
6. Update `repair_index.json`.
7. Rerun coverage audit only for affected videos.

## Resumability

Use `video_rel + start_ms + end_ms` as the repair key. Skip completed repair keys unless input hash changed.

## Acceptance Criteria

- Every repaired range is represented as a patch.
- Affected videos recheck as `COMPLETE_WITH_REPAIR` or `REQUIRES_REVIEW`.
- No formal ASR state is mutated by the repair workflow.

## Final Report Format

Report requested ranges, repaired ranges, review ranges, failed ranges, cost-sensitive retries, and recheck result.

