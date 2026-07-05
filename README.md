# course-subtitle-forge

A Codex-driven course subtitle pipeline skill: batch ASR, retry recovery, gap audit, targeted repair, LLM subtitle editing, NAS sync, forced alignment, and verification.

中文说明：一个用于长视频课程字幕处理的 Codex Skill / 自动化模板，支持批量 ASR、失败补漏、完整性审计、定点修复、LLM 字幕优化、NAS 同步、强制对齐时间轴校准和最终 hash 验证。

This repository contains reusable workflow prompts, safety rules, schemas, and lightweight Python utilities. It does not contain course videos, private subtitles, raw ASR responses, model logs, API keys, or user-specific paths.

## Suitable Use Cases

- You own or are authorized to process long-form course videos.
- You need resumable batch ASR and repair workflows.
- You need to verify transcript coverage before LLM editing.
- You need to sync final SRT files to another filesystem or NAS safely.
- You need forced alignment that preserves final subtitle text.

## Non-Use Cases

- Downloading, cracking, or redistributing copyrighted course content.
- Publishing third-party subtitles or private transcripts.
- Using old subtitle text to fake ASR coverage.
- Blindly applying a global time offset to locally drifting subtitles.
- Replacing files without backup, plan, and hash verification.

## Core Workflow

```mermaid
flowchart LR
  A["Course videos"] --> B["Batch ASR"]
  B --> C["Retry recovery"]
  C --> D["Full coverage audit"]
  D --> E{"Gaps?"}
  E -- yes --> F["Targeted gap repair"]
  F --> D
  E -- no --> G["LLM subtitle editing"]
  G --> H["SRT sync plan"]
  H --> I["Backup + atomic replace"]
  I --> J["Forced alignment"]
  J --> K["Final verification"]
```

## Quick Start

```bash
git clone <your-fork-url> course-subtitle-forge
cd course-subtitle-forge
python -m pytest tests
cp config.example.yaml config.yaml
cp .env.example .env
```

Edit `config.yaml` with placeholder-free local paths that you are authorized to use. Keep secrets in `.env` or a system secret manager.

## Configuration

`config.example.yaml` defines the main knobs:

- `project_root`: workspace for generated state, reports, caches, and outputs.
- `course_root`: local course directory containing videos and SRT files.
- `nas_course_root`: optional mounted destination for final SRT sync.
- `scope`: include/exclude rules and start boundary.
- `asr`: provider, model, chunk size, overlap, and concurrency.
- `llm_editing`: model and cue-preservation settings.
- `alignment`: forced aligner and fallback settings.
- `safety`: dry-run, backup, atomic replace, hash verification, and video immutability.

## Recommended Workflow

1. Run a read-only inventory and scope check.
2. Run batch ASR with concurrency 1 until the provider and machine are stable.
3. Reconcile official success, retry success, transport retry, paid retry, repair patches, and final gap repair into one coverage audit.
4. Repair only verified gaps and keep repair files as patches.
5. Edit subtitles only after coverage is complete.
6. Build an SRT sync plan before writing to local or NAS targets.
7. Back up every target before atomic replacement.
8. Run forced alignment with text-preservation checks.
9. Verify cue count, text hash, timeline hash, local hash, NAS hash, and temporary-file cleanup.

## Safety Notes

- This project does not provide or distribute any course content.
- You must ensure you have the right to process the videos and subtitles.
- The default workflow does not upload audio or subtitles to cloud services.
- API keys must be injected through `.env` or a system key manager.
- Every write operation should follow: plan, backup, atomic replace, hash verify.
- Never use `rsync --delete` in NAS sync workflows unless you write and review a separate deletion plan.
- Never modify video files.

## Supported Model Backends

All model backends are configurable. Typical choices:

- ASR: Mimo-compatible ASR, OpenAI-compatible local or remote ASR, Whisper, or another provider.
- LLM editing: an API or local LLM that can preserve cue count and time axis.
- Forced alignment: Qwen-style forced aligner, stable-ts, Whisper anchors, or another local aligner.

### Mimo ASR Note

Mimo ASR is a particularly strong backend to evaluate for course transcription. In difficult lecture audio, including lower-quality recordings and mixed Chinese, English, mathematical notation, and Greek-letter symbols, it can produce surprisingly accurate transcripts. That makes it useful not only for first-pass ASR, but also for targeted gap repair where a small missing range needs high-quality recovery.

Treat Mimo like any external ASR provider: configure endpoint and credentials through environment variables, keep raw responses out of git, cap paid retries, and verify coverage with the audit stage instead of trusting provider success metadata alone.

The scripts in this repository do not download or run large models by default.

## Resumability

Long-running tasks should persist:

- `state/completed.jsonl`
- `state/progress.json`
- `state/coverage_audit.json`
- `state/repair_index.json`
- `state/sync_plan.json`
- `state/alignment_summary.json`

Every task key should be stable and reproducible from relative course path plus chunk or cue range.

## NAS Sync Strategy

NAS writes must be treated as a separate stage:

- Discover or configure exactly one destination.
- Build a sync plan and stop on ambiguous mappings.
- Back up only files that will be replaced.
- Write to a temporary file on the same destination filesystem.
- Verify SHA-256 before atomic rename.
- Re-read the final file and compare local/NAS hashes.
- Leave videos untouched.

## Forced Alignment Strategy

Forced alignment must preserve the final subtitle text:

- Do not rewrite cue text.
- Do not add, delete, merge, or split cues.
- Build local audio windows rather than a whole-video global offset.
- Use high-confidence acoustic anchors directly.
- Use stable fallback or interpolation for low-confidence windows.
- Reject any candidate that changes cue text, cue count, cue order, or monotonic timing.

## FAQ

**Does this repository include course data?**  
No. It includes only code, prompts, schemas, and fictional examples.

**Can I use cloud ASR?**  
Yes, if your policy and rights allow it. Configure the provider explicitly and keep keys out of git.

**Can I sync to NAS automatically?**  
Yes, after a reviewed plan, backup, atomic replacement, and hash verification.

**Can I use a global subtitle offset?**  
Only for a clearly uniform offset. This workflow is designed for local drift, where global offsets are unsafe.

## License

Code is released under the MIT License. Users are responsible for copyright compliance for any media, subtitles, transcripts, or model outputs they process.
