# Full Coverage Audit Prompt

## Task Goal

Reconstruct full video coverage from every authoritative source. Do not trust a single manifest.

## Inputs

- Official ASR success records
- Retry success records
- Transport retry records
- Paid retry records
- Repair patch index
- Final gap repair index
- Course inventory

## Outputs

- `state/coverage_audit.json`
- `reports/example_coverage_audit.md`
- Optional affected-video queue

## Forbidden

- Do not classify a video complete because a manifest says completed.
- Do not hide repair patches inside full transcripts.
- Do not rewrite ASR state during audit.
- Do not include raw transcript text in shareable reports.

## Read-Only Checks

1. Build expected chunk ranges from video duration and config.
2. Normalize all source task keys.
3. Load every success and repair source.
4. Detect overlaps, gaps, duplicate ranges, and conflicting sources.

## Execution Steps

1. Merge coverage from:
   - official success
   - retry success
   - transport retry
   - paid retry
   - repair patch
   - final gap repair
2. Reconstruct timeline coverage per video.
3. Classify every video:
   - `COMPLETE`
   - `COMPLETE_WITH_REPAIR`
   - `UNRESOLVED_GAP`
   - `UNRESOLVED_CONTENT_FAILURE`
   - `REQUIRES_REVIEW`
   - `NOT_READY`
   - `EXCLUDED_BY_USER`
4. Write a compact report without transcript text.

## Resumability

The audit is deterministic from input state. It may be rerun at any time.

## Acceptance Criteria

- Every included video has exactly one final coverage classification.
- Every unresolved interval has an absolute time range and source reason.
- Repair patches are traceable as patches.

## Final Report Format

Report classification counts, unresolved ranges, repair counts, excluded scope, and next recommended action.

