# Forced Alignment Prompt

## Task Goal

Calibrate SRT time axis against audio while preserving final subtitle text exactly.

## Inputs

- Final SRT files
- Matching video files
- Alignment config
- Optional fallback ASR/aligner config

## Outputs

- Aligned SRT candidates
- Per-video alignment reports
- `state/alignment_summary.json`
- Final local/NAS verification reports

## Forbidden

- Do not modify subtitle text.
- Do not change cue count or cue order.
- Do not split, merge, add, or delete cues.
- Do not use a global offset for local drift.
- Do not modify video files.
- Do not accept candidates with timeline issues.

## Read-Only Checks

1. Parse source SRT and compute cue text hash, full text hash, cue count, and time hash.
2. Verify video duration.
3. Build local alignment windows around cue boundaries.
4. Confirm fallback models are configured but not required for every window.

## Execution Steps

1. Extract local audio windows.
2. Run primary forced aligner.
3. Score cue confidence.
4. Send low-confidence windows to stable-ts, Whisper, or local ASR anchors.
5. Build a local offset curve from high-confidence anchors.
6. Interpolate safe low-confidence ranges.
7. Validate monotonic timeline.
8. Render timecode-only candidate.
9. Verify text hash and cue count unchanged.
10. Replace only after backup and final all-ready summary.

## Resumability

Persist every window result and per-video report. Resume from the first missing or invalid window.

## Acceptance Criteria

- All target videos are ready.
- `unresolved_fallback_count = 0`.
- Cue text hash and cue count match baseline.
- Local and destination hashes are verified after replacement.

## Final Report Format

Report target count, ready count, fallback count, interpolation count, changed cue count, unchanged cue count, hash mismatches, backup root, and verification report path.

