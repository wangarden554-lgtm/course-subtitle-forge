---
name: course-subtitle-forge
description: A Codex-driven course subtitle pipeline skill for batch ASR, retry recovery, gap audit, targeted repair, LLM subtitle editing, NAS sync, forced alignment, and final verification.
---

# course-subtitle-forge

## Purpose

Use this skill when a user needs to process authorized long-form course videos into final watchable SRT subtitles:

```text
ASR
-> retry recovery
-> coverage audit
-> targeted repair
-> LLM editing
-> SRT sync
-> forced alignment
-> final verification
```

The skill is designed for local, resumable, evidence-backed workflows. It favors read-only audit first, explicit plans before writes, and cryptographic verification after mutation.

## Non-Goals

Do not use this skill to:

- Crack or bypass DRM.
- Download or distribute unauthorized course content.
- Publish copyrighted subtitles.
- Use old subtitle text to fake ASR output.
- Replace files before backing them up.
- Modify video files.
- Leak API keys or service credentials.
- Commit raw ASR responses, private model logs, or payment logs.
- Auto-delete NAS files.
- Use a global fixed offset as a substitute for local forced alignment.

## Golden Rules

1. Read-only audit before mutation.
2. Never trust `manifest completed` without coverage reconstruction.
3. Treat repair files as patches, not full transcripts.
4. Use task keys for retry reconciliation.
5. Preserve final subtitle text during time alignment.
6. Always backup before replacing.
7. Always hash-verify after replacing.
8. Never modify video files.
9. Keep every long-running task resumable.
10. Stop on ambiguity unless the prompt defines a safe fallback.

## Operating Pattern

1. Confirm scope, course root, state root, and output root.
2. Load `config.yaml` or ask for only the minimum missing values.
3. Build an inventory of videos, subtitles, chunks, task keys, and existing reports.
4. Run read-only validation before starting any model or write operation.
5. For long tasks, write progress JSON after every chunk/window/video.
6. Use stable relative paths in reports; avoid absolute personal paths in shareable artifacts.
7. Before replacement, require a plan with counts and reasons.
8. After replacement, verify text hash, cue count, time hash, file hash, and destination parity.

## Privacy Requirements

Never commit or print:

- Real private filesystem paths.
- Real NAS mount names.
- Real course titles if they identify private content.
- Subtitle body text.
- Raw model responses.
- API keys or Authorization headers.
- Full Codex or chat transcripts.

Use placeholders like `/path/to/project`, `/path/to/course_root`, and `/Volumes/NAS/Courses`.

## Prompt Routing

- Batch ASR: `prompts/01_batch_asr.md`
- Transport retry: `prompts/02_transport_retry.md`
- Coverage audit: `prompts/03_full_coverage_audit.md`
- Targeted repair: `prompts/04_targeted_gap_repair.md`
- LLM subtitle editing: `prompts/05_llm_subtitle_editing.md`
- NAS SRT sync: `prompts/06_nas_srt_sync.md`
- Forced alignment: `prompts/07_forced_alignment.md`
- Final verification: `prompts/08_final_verification.md`

