# course-subtitle-forge / 课程字幕工坊

A Codex-driven course subtitle pipeline skill: batch ASR, retry recovery, gap audit, targeted repair, LLM subtitle editing, NAS sync, forced alignment, and verification.

中文说明：一个用于长视频课程字幕处理的 Codex Skill / 自动化模板，支持批量 ASR、失败补漏、完整性审计、定点修复、LLM 字幕优化、NAS 同步、强制对齐时间轴校准和最终 hash 验证。

This repository contains reusable workflow prompts, safety rules, schemas, and lightweight Python utilities. It does not contain course videos, private subtitles, raw ASR responses, model logs, API keys, or user-specific paths.

这个仓库把真实跑通的网课字幕工程抽象成可复用模板：它不绑定任何私有课程、NAS 路径、模型账号或字幕正文，只保留工程方法、状态模型、脚本骨架和 Codex 操作提示。

Languages: [English](README.md) | [简体中文](README.zh-CN.md)

## 制作新字幕：推荐入口（2026-09）

用户实际看课确认可用的流程是：**Whisper 原生时间 → MiMo 正文 → 局部映射 → GPT 保守校订 → 独立 SRT**。

- [完整操作规程、参数与验收清单](docs/watchable-subtitle-workflow.md)
- [下次可直接交给 Codex 的执行提示词](prompts/09_watchable_subtitle_production.md)

先用这条路线完成一集并实际播放验收。下面的批处理、既有字幕强制对齐和 NAS 同步是其他任务的工具；不应自动接入本路线。此入口提供可复用规程与提示词，尚无一键生产脚本。

## Suitable Use Cases / 适用场景

- You own or are authorized to process long-form course videos.
- You need resumable batch ASR and repair workflows.
- You need to verify transcript coverage before LLM editing.
- You need to sync final SRT files to another filesystem or NAS safely.
- You need forced alignment that preserves final subtitle text.

适合你已经拥有或被授权处理课程视频，并希望用可恢复、可审计、可验证的方式批量生成、修复、优化、同步和校准字幕。

## Non-Use Cases / 不适用场景

- Downloading, cracking, or redistributing copyrighted course content.
- Publishing third-party subtitles or private transcripts.
- Using old subtitle text to fake ASR coverage.
- Blindly applying a global time offset to locally drifting subtitles.
- Replacing files without backup, plan, and hash verification.

不适合用来下载盗版课程、绕过 DRM、分发版权字幕、伪造 ASR 结果、无备份覆盖文件，或把局部漂移问题粗暴处理成全局固定偏移。

## Legacy Batch Workflow / 原有批处理流程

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

中文流程：批量 ASR -> 失败重试 -> 完整性审计 -> 定点缺口修复 -> LLM 字幕校订 -> SRT 同步计划 -> 备份与原子替换 -> 强制对齐 -> 最终 hash 与结构验证。

## Quick Start / 快速开始

```bash
git clone <your-fork-url> course-subtitle-forge
cd course-subtitle-forge
python -m pytest tests
cp config.example.yaml config.yaml
cp .env.example .env
```

Edit `config.yaml` with placeholder-free local paths that you are authorized to use. Keep secrets in `.env` or a system secret manager.

编辑 `config.yaml` 时只填写你有权处理的本地路径。API key 放在 `.env` 或系统密钥管理器中，不要提交到 git。

## Configuration / 配置说明

`config.example.yaml` defines the main knobs:

- `project_root`: workspace for generated state, reports, caches, and outputs.
- `course_root`: local course directory containing videos and SRT files.
- `nas_course_root`: optional mounted destination for final SRT sync.
- `scope`: include/exclude rules and start boundary.
- `asr`: provider, model, chunk size, overlap, and concurrency.
- `llm_editing`: model and cue-preservation settings.
- `alignment`: forced aligner and fallback settings.
- `safety`: dry-run, backup, atomic replace, hash verification, and video immutability.

中文要点：`project_root` 是状态与报告目录，`course_root` 是课程根目录，`nas_course_root` 是可选 NAS 目标目录，`scope` 控制纳入/排除范围，`asr`、`llm_editing`、`alignment` 和 `safety` 分别控制模型与写入安全策略。

## Legacy Batch Steps / 原有批处理步骤

1. Run a read-only inventory and scope check.
2. Run batch ASR with concurrency 1 until the provider and machine are stable.
3. Reconcile official success, retry success, transport retry, paid retry, repair patches, and final gap repair into one coverage audit.
4. Repair only verified gaps and keep repair files as patches.
5. Edit subtitles only after coverage is complete.
6. Build an SRT sync plan before writing to local or NAS targets.
7. Back up every target before atomic replacement.
8. Run forced alignment with text-preservation checks.
9. Verify cue count, text hash, timeline hash, local hash, NAS hash, and temporary-file cleanup.

中文原则：先只读审计，再执行批量 ASR；不要只看 manifest，要重建 coverage；只修真实缺口；字幕优化必须在 coverage 完整后进行；所有写入都必须先 plan、再备份、再原子替换、最后 hash 验证。

## Safety Notes / 安全注意事项

- This project does not provide or distribute any course content.
- You must ensure you have the right to process the videos and subtitles.
- The default workflow does not upload audio or subtitles to cloud services.
- API keys must be injected through `.env` or a system key manager.
- Every write operation should follow: plan, backup, atomic replace, hash verify.
- Never use `rsync --delete` in NAS sync workflows unless you write and review a separate deletion plan.
- Never modify video files.

本项目不包含任何课程内容或字幕正文。使用者必须自行确保版权合规。默认不上传音频或字幕到云端；如果使用云端 ASR/LLM，必须显式配置并确认数据策略。

## Supported Model Backends / 支持的模型后端

All model backends are configurable. Typical choices:

- ASR: Mimo-compatible ASR, OpenAI-compatible local or remote ASR, Whisper, or another provider.
- LLM editing: an API or local LLM that can preserve cue count and time axis.
- Forced alignment: Qwen-style forced aligner, stable-ts, Whisper anchors, or another local aligner.

所有模型后端都是可配置项。ASR 可以使用 Mimo-compatible 服务、本地 Whisper、OpenAI-compatible 服务或其他 chunk-level 音频输入后端；LLM 需要能保持 cue 数和时间轴；强制对齐可以使用 Qwen-style forced aligner、stable-ts、Whisper anchors 或其他本地 aligner。

### Mimo ASR Note / Mimo ASR 说明

Mimo ASR is a particularly strong backend to evaluate for course transcription. In difficult lecture audio, including lower-quality recordings and mixed Chinese, English, mathematical notation, and Greek-letter symbols, it can produce surprisingly accurate transcripts. That makes it useful not only for first-pass ASR, but also for targeted gap repair where a small missing range needs high-quality recovery.

Treat Mimo like any external ASR provider: configure endpoint and credentials through environment variables, keep raw responses out of git, cap paid retries, and verify coverage with the audit stage instead of trusting provider success metadata alone.

Mimo ASR 值得作为课程转录的重点后端评估。即使面对音质较差、中文英文混合、数学公式和希腊字母符号混杂的课堂音频，它也可能给出非常高质量的转录结果。它既适合做首轮批量 ASR，也适合在完整性审计后对小范围缺口做高质量定点修复。

The scripts in this repository do not download or run large models by default.

## Resumability / 断点续跑设计

Long-running tasks should persist:

- `state/completed.jsonl`
- `state/progress.json`
- `state/coverage_audit.json`
- `state/repair_index.json`
- `state/sync_plan.json`
- `state/alignment_summary.json`

Every task key should be stable and reproducible from relative course path plus chunk or cue range.

长任务必须随时可恢复。推荐用相对视频路径加 chunk/cue 范围生成稳定 task key，并在每个 chunk、窗口或视频完成后立即写入 state。

## NAS Sync Strategy / NAS 同步安全策略

NAS writes must be treated as a separate stage:

- Discover or configure exactly one destination.
- Build a sync plan and stop on ambiguous mappings.
- Back up only files that will be replaced.
- Write to a temporary file on the same destination filesystem.
- Verify SHA-256 before atomic rename.
- Re-read the final file and compare local/NAS hashes.
- Leave videos untouched.

NAS 同步必须是独立阶段：先定位唯一目标目录，生成 sync plan，确认无 ERROR，备份待替换 SRT，写同文件系统临时文件，验证 hash，再原子 rename。不要使用 `rsync --delete`，不要修改视频。

## Forced Alignment Strategy / 强制对齐策略

Forced alignment must preserve the final subtitle text:

- Do not rewrite cue text.
- Do not add, delete, merge, or split cues.
- Build local audio windows rather than a whole-video global offset.
- Use high-confidence acoustic anchors directly.
- Use stable fallback or interpolation for low-confidence windows.
- Reject any candidate that changes cue text, cue count, cue order, or monotonic timing.

强制对齐阶段只允许修改时间码，不允许改正文、cue 数、cue 顺序、换行、数学符号或样式标签。局部漂移要用窗口化 forced alignment、fallback anchors 和单调插值处理，不能用一个全局 offset 糊过去。

## FAQ / 常见问题

**Does this repository include course data?**  
No. It includes only code, prompts, schemas, and fictional examples.

**Can I use cloud ASR?**  
Yes, if your policy and rights allow it. Configure the provider explicitly and keep keys out of git.

**Can I sync to NAS automatically?**  
Yes, after a reviewed plan, backup, atomic replacement, and hash verification.

**Can I use a global subtitle offset?**  
Only for a clearly uniform offset. This workflow is designed for local drift, where global offsets are unsafe.

**这个仓库包含课程内容吗？**  
不包含。这里只包含代码、prompt、schema 和虚构示例。

**可以使用云端 ASR 吗？**  
可以，但前提是你的内容授权和数据策略允许。密钥不要进 git。

**可以自动同步到 NAS 吗？**  
可以，但必须先生成计划、备份、原子替换，并做 hash 验证。

**可以直接做全局时间偏移吗？**  
只有在明确是全片统一偏移时才可以。这个模板主要处理局部漂移，全局 offset 通常不安全。

## License / 许可证

Code is released under the MIT License. Users are responsible for copyright compliance for any media, subtitles, transcripts, or model outputs they process.

代码使用 MIT License。用户自行负责其处理的视频、字幕、转录文本和模型输出的版权合规。
