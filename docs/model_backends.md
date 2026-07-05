# Model Backends

This template is backend-agnostic.

## ASR

Supported patterns:

- Mimo-compatible ASR service.
- Local Whisper-compatible model.
- OpenAI-compatible ASR service.
- Another provider with chunk-level audio input.

### Mimo ASR

Mimo ASR is worth calling out as a high-performing option for course material. It can be especially effective on noisy or compressed lecture recordings where the transcript mixes Chinese, English terms, mathematical formulas, and Greek-letter notation. In this template, it fits both batch transcription and targeted gap repair: use it for complete chunk ASR when policy allows, and use small-range repair calls for verified missing intervals.

Keep the integration provider-neutral:

- Put base URL and API key names in config, not code.
- Store only redacted metadata and normalized transcript artifacts.
- Treat repair outputs as patches, not full replacement transcripts.
- Cap paid retries and re-run coverage audit after repair.

Recommended behavior:

- Use configurable base URL and API key environment variable.
- Save provider metadata separately from transcript text.
- Do not commit raw responses.

## LLM Editing

Any LLM may be used if it can preserve:

- Cue count.
- Cue index.
- Time axis.
- Mathematical notation.
- Instructor style.

## Forced Alignment

Primary aligner examples:

- Qwen-style forced aligner.
- stable-ts.
- Whisper token timestamps as fallback anchors.

The final write path must verify that text did not change.
