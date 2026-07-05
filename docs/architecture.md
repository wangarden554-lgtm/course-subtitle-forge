# Architecture

`course-subtitle-forge` is organized as a staged pipeline. Each stage has separate state, reports, and write boundaries.

## Stages

1. Inventory and scope resolution.
2. Batch ASR.
3. Transport retry.
4. Full coverage audit.
5. Targeted repair patches.
6. LLM subtitle editing.
7. SRT sync planning and replacement.
8. Forced alignment.
9. Final verification.

## Design Principles

- Every long task is resumable.
- Every mutation has a prior read-only plan.
- Every replacement has a backup and hash proof.
- Repair artifacts are patches, not a second full transcript source.
- Time alignment preserves final subtitle text.
- Video files are read-only inputs.

## Suggested State Layout

```text
project/
  state/
  reports/
  outputs/
  cache/
  backups/
  logs/
```

Open-source examples should use only fictional paths and filenames.

