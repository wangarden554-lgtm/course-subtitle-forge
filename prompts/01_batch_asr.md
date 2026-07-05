# Batch ASR Prompt

## Task Goal

Transcribe authorized course videos into chunk-level ASR artifacts with resumable state.

## Inputs

- Course root: `/path/to/course_root`
- Output root: `/path/to/project/outputs/asr`
- State root: `/path/to/project/state`
- ASR provider config from environment variables

## Outputs

- `state/completed.jsonl`
- `state/progress.json`
- `outputs/asr/<relative-video>/<task-key>.json`

## Forbidden

- Do not upload data unless the configured backend explicitly requires it and the user has authorized it.
- Do not log API keys.
- Do not overwrite successful chunks.
- Do not infer success from a process exit code alone.

## Read-Only Checks

1. Build video inventory.
2. Compute stable task keys from relative path and chunk range.
3. Check existing chunk outputs and input hashes.
4. Confirm concurrency and chunk duration are safe.

## Execution Steps

1. Extract chunk audio to a temporary working directory.
2. Send the chunk to the configured ASR backend.
3. Validate non-empty parseable response.
4. Save redacted metadata and transcript artifact.
5. Append completion state.
6. Clean temporary audio after successful persistence.

## Resumability

Resume by skipping task keys already present in `completed.jsonl` with matching input hash.

## Acceptance Criteria

- Every planned chunk is complete, skipped by scope, or classified with a retryable/non-retryable error.
- No raw credentials or private paths are present in saved artifacts.

## Final Report Format

Return total chunks, completed chunks, failed chunks by class, retry queue path, and elapsed time.

