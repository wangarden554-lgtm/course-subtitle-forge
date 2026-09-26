# Workflow Checklist

> 新制作可观看字幕时，优先采用 [Whisper + MiMo 单视频流程](watchable-subtitle-workflow.md) 及 [执行提示词](../prompts/09_watchable_subtitle_production.md)。本文件以下保留原有批处理/同步流程，不是新路线的必经步骤。

## Preflight

- [ ] Confirm content rights.
- [ ] Confirm scope and exclusions.
- [ ] Confirm no secrets in config.
- [ ] Confirm output and backup roots.

## ASR

- [ ] Build task keys.
- [ ] Run batch ASR.
- [ ] Retry only transport failures.
- [ ] Persist progress after every chunk.

## Coverage

- [ ] Reconstruct from every source.
- [ ] Classify every video.
- [ ] Repair only true gaps.
- [ ] Re-run coverage for affected videos.

## Editing

- [ ] Edit only coverage-complete videos.
- [ ] Preserve cue count and time axis.
- [ ] Validate every batch.

## Sync

- [ ] Build plan.
- [ ] Verify `ERROR=0`.
- [ ] Back up replace targets.
- [ ] Atomic replace and hash verify.

## Alignment

- [ ] Preserve text.
- [ ] Use local windows.
- [ ] Reject timeline issues.
- [ ] Verify local and NAS hashes.

