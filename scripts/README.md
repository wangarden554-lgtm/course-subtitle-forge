# Scripts

These scripts are lightweight, dependency-free skeletons for building a safe course subtitle pipeline.

They intentionally do not download models, call private APIs, or assume any private course layout.

## Utilities

- `verify_srt.py`: parse and validate SRT files; emit cue count, text hash, and timeline hash.
- `subtitle_text_hash.py`: compute text-only hashes for SRT files.
- `hash_manifest.py`: generate SHA-256 manifests for files.
- `build_sync_plan.py`: build a dry-run SRT sync plan.
- `audit_coverage.py`: merge multiple coverage sources into video classifications.
- `align_time_axis.py`: forced-alignment skeleton with text-preservation checks.
- `repair_index_schema.py`: validate repair-index JSON structure.

Run tests from the repository root:

```bash
python -m pytest tests
```

