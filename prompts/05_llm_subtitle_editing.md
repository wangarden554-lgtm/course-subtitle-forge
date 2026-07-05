# LLM Subtitle Editing Prompt

## Task Goal

Lightly edit complete ASR subtitles into readable SRT while preserving cue count and timing.

## Inputs

- Coverage-complete ASR text or draft SRT
- Existing cue structure
- LLM provider config

## Outputs

- Final edited SRT candidates
- Editing QA report
- Text hash and cue count manifest

## Forbidden

- Do not edit videos that are not coverage-complete.
- Do not change timecodes.
- Do not add, delete, merge, or split cues.
- Do not rewrite a lecture into a textbook.
- Do not remove the instructor's spoken reasoning style.
- Do not expose API keys or raw LLM responses.

## Read-Only Checks

1. Confirm `coverage_audit` has no unresolved gap for the video.
2. Parse source SRT.
3. Count cues and hash initial time axis.
4. Build per-cue editing batches.

## Execution Steps

1. Edit text lightly for punctuation, obvious ASR errors, and readability.
2. Preserve cue indices and timecodes exactly.
3. Validate cue count and time hash after every batch.
4. Reject any batch that changes structure.
5. Save final candidate and QA report.

## Resumability

Persist batch-level editing state. Resume from the first unverified batch.

## Acceptance Criteria

- Cue count unchanged.
- Time axis unchanged.
- Edited text passes local quality checks.
- No unresolved coverage items remain.

## Final Report Format

Report videos edited, batches accepted, batches rejected, structural failures, and output paths.

