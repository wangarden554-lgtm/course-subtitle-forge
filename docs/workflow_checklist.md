# Workflow Checklist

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

