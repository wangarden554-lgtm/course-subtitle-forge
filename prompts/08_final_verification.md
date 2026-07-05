# Final Verification Prompt

## Task Goal

Prove that the subtitle pipeline completed safely and that outputs match the requested scope.

## Inputs

- Alignment or editing plan
- Replacement manifest
- Local course root
- Optional NAS course root
- Backup root

## Outputs

- `reports/final_verification.md`
- `state/alignment_summary.json`
- `state/nas_alignment_sync_result.json`

## Forbidden

- Do not rely only on a green command exit code.
- Do not skip hash verification.
- Do not ignore excluded scope.
- Do not report completion if any evidence is missing.

## Read-Only Checks

1. Reconstruct target scope and excluded scope.
2. Verify every target output exists.
3. Recompute cue count, text hash, time hash, and file hash.
4. Compare local and NAS hashes when NAS is enabled.
5. Check backup count and traceability.
6. Confirm temporary files are cleaned.

## Execution Steps

1. Load final manifests.
2. Validate every target row.
3. Validate no excluded row was mutated.
4. Validate no video file size or mtime changed.
5. Write final reports.

## Resumability

Final verification is read-only and can be rerun at any time.

## Acceptance Criteria

- `local_srt_exists = target_count`
- `nas_srt_exists = target_count` when NAS is enabled
- `cue_text_hash_match = target_count`
- `cue_count_match = target_count`
- `local_nas_hash_match = target_count`
- `unresolved = 0`
- `temporary_files = 0`
- `modified_video_files = 0`

## Final Report Format

Report a compact table of completion conditions with pass/fail status and exact evidence paths.

