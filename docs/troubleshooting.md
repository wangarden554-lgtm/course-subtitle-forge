# Troubleshooting

## A long NAS sync looks stuck

Check the progress JSONL or destination file timestamps. Large NAS writes and hash verification can be slow. Do not kill the process unless there is clear evidence of no progress.

## Coverage says complete but a video has a gap

Rebuild coverage from all sources. Do not trust a single completed manifest. Look for retry outputs, repair patches, and overlapping ranges.

## A retry queue contains content-QC failures

Separate transport failures from content failures. Retry only confirmed transport items. Content gaps should go through targeted repair.

## LLM editing changed cue count

Reject the batch. Re-run with a smaller cue batch and explicit structure preservation.

## Forced alignment creates overlaps

Reject the candidate, inspect window boundaries, and use fallback anchors or monotonic interpolation.

## Destination hashes differ after sync

Stop. Keep backups. Recompute source and destination hashes, then inspect whether the destination path mapping is wrong or the destination file changed externally.

