---
name: course-subtitle-forge
description: A Codex-driven course subtitle pipeline skill for batch ASR, retry recovery, gap audit, targeted repair, LLM subtitle editing, NAS sync, forced alignment, and final verification.
---

# course-subtitle-forge / 课程字幕工坊

## Purpose / 用途

Use this skill when a user needs to process authorized long-form course videos into final watchable SRT subtitles:

当用户需要把已授权的长视频课程处理成最终可观看的 SRT 字幕时使用本 Skill。它覆盖从 ASR、失败恢复、完整性审计、定点修复、LLM 字幕校订、SRT 同步、强制对齐到最终验证的完整工程流程。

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

本 Skill 面向本地优先、可断点续跑、有证据链的字幕工程：先只读审计，再执行写入；先生成 plan，再备份和原子替换；最终用 hash 与结构校验证明结果。

## Non-Goals / 非目标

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

不要把本 Skill 用于破解 DRM、下载盗版课程、分发版权字幕、泄露 API key、上传 raw response、无备份覆盖文件、修改视频文件，或用全局固定偏移冒充局部强制对齐。

## Golden Rules / 黄金规则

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

中文原则：先只读审计；不要只相信 completed manifest；repair 是 patch，不是完整转录；用 task key 对齐 retry；时间轴校准必须保留最终字幕正文；替换前备份；替换后 hash 验证；永远不改视频；长任务必须可恢复；路径歧义时停止。

## Operating Pattern / 操作模式

1. Confirm scope, course root, state root, and output root.
2. Load `config.yaml` or ask for only the minimum missing values.
3. Build an inventory of videos, subtitles, chunks, task keys, and existing reports.
4. Run read-only validation before starting any model or write operation.
5. For long tasks, write progress JSON after every chunk/window/video.
6. Use stable relative paths in reports; avoid absolute personal paths in shareable artifacts.
7. Before replacement, require a plan with counts and reasons.
8. After replacement, verify text hash, cue count, time hash, file hash, and destination parity.

操作时先确认 scope、课程根目录、state 根目录和输出目录；读取配置；构建视频、字幕、chunk、task key 和既有报告 inventory；任何模型调用或写入前都先做只读验证；长任务每完成一个 chunk/window/video 就落盘 progress。

## Privacy Requirements / 隐私要求

Never commit or print:

- Real private filesystem paths.
- Real NAS mount names.
- Real course titles if they identify private content.
- Subtitle body text.
- Raw model responses.
- API keys or Authorization headers.
- Full Codex or chat transcripts.

Use placeholders like `/path/to/project`, `/path/to/course_root`, and `/Volumes/NAS/Courses`.

不要提交或输出真实个人路径、真实 NAS 名称、可识别的真实课程标题、字幕正文、raw model response、API key、Authorization header 或完整对话原文。可分享文档统一使用 `/path/to/project`、`/path/to/course_root`、`/Volumes/NAS/Courses` 这类占位符。

## Prompt Routing / Prompt 路由

- Batch ASR: `prompts/01_batch_asr.md`
- Transport retry: `prompts/02_transport_retry.md`
- Coverage audit: `prompts/03_full_coverage_audit.md`
- Targeted repair: `prompts/04_targeted_gap_repair.md`
- LLM subtitle editing: `prompts/05_llm_subtitle_editing.md`
- NAS SRT sync: `prompts/06_nas_srt_sync.md`
- Forced alignment: `prompts/07_forced_alignment.md`
- Final verification: `prompts/08_final_verification.md`

中文路由：批量 ASR、传输失败重试、全量 coverage audit、定点缺口修复、LLM 字幕校订、NAS SRT 同步、强制对齐和最终验证分别对应 `prompts/` 下的模板。
