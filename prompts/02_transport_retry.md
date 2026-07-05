# Transport Retry Prompt

## Task Goal

Retry confirmed transport failures without reprocessing successful chunks or content-QC false positives.

## Inputs

- `state/progress.json`
- `state/completed.jsonl`
- `state/retry_queue.json`
- ASR output root

## Outputs

- `state/transport_retry_progress.json`
- `state/transport_retry_completed.jsonl`
- Updated retry report

## Forbidden

- Do not rerun chunks that already have valid ASR output.
- Do not treat content quality failures as transport failures.
- Do not loop paid retries indefinitely.
- Do not restart live batch workers unless explicitly asked.

## Read-Only Checks

1. Inspect retry queue.
2. Classify each failure: rate limit, timeout, parse error, empty success, server error, content QC, or unknown.
3. Confirm retry budget and backoff policy.

## Execution Steps

1. Retry only transport-classified task keys.
2. Respect provider `retry_after` when present.
3. Persist every retry attempt.
4. Move repeated transport failures to deferred retry.
5. Leave content-QC items for coverage audit or targeted repair.

## Resumability

Use task key plus attempt number. Never infer retry completion from filename alone.

## Acceptance Criteria

- Successful retries have valid ASR artifacts.
- Remaining failures are classified and not mixed with content-QC false positives.

## Final Report Format

Report retried count, recovered count, deferred transport count, content failures left untouched, and next queue path.

