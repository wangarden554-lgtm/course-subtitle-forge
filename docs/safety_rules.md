# Safety Rules

## Privacy

- Do not commit API keys, Authorization headers, cookies, or account IDs.
- Do not commit raw ASR or LLM responses.
- Do not commit private course titles, transcript text, or full personal paths.
- Use placeholders in shareable reports.

## Filesystem

- Generate plans before writes.
- Back up every file before replacement.
- Use atomic rename on the same filesystem.
- Re-read replaced files and verify hashes.
- Never modify video files.

## NAS

- Stop when destination discovery is ambiguous.
- Do not use `rsync --delete`.
- Do not write temporary model files to NAS.
- Keep NAS sync separate from subtitle generation logic.

## Model Calls

- Keep concurrency low until the backend is proven stable.
- Redact provider responses before reports.
- Treat rate limits and network failures as transport, not content failures.

