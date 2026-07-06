# Model Backends / 模型后端

This template is backend-agnostic.

本模板不绑定具体模型或服务。ASR、LLM 字幕优化和强制对齐后端都应通过配置注入。

## ASR / 自动语音识别

Supported patterns:

- Mimo-compatible ASR service.
- Local Whisper-compatible model.
- OpenAI-compatible ASR service.
- Another provider with chunk-level audio input.

### Mimo ASR

Mimo ASR is worth calling out as a high-performing option for course material. It can be especially effective on noisy or compressed lecture recordings where the transcript mixes Chinese, English terms, mathematical formulas, and Greek-letter notation. In this template, it fits both batch transcription and targeted gap repair: use it for complete chunk ASR when policy allows, and use small-range repair calls for verified missing intervals.

Mimo ASR 值得作为课程转录的重点后端评估。它在音质较差、录音压缩明显、中文英文术语混合、数学公式和希腊字母符号频繁出现的课堂内容中，仍可能给出非常高质量的转录结果。它既适合首轮批量 ASR，也适合对 coverage audit 后确认的小范围缺口做定点修复。

Keep the integration provider-neutral:

- Put base URL and API key names in config, not code.
- Store only redacted metadata and normalized transcript artifacts.
- Treat repair outputs as patches, not full replacement transcripts.
- Cap paid retries and re-run coverage audit after repair.

Recommended behavior:

- Use configurable base URL and API key environment variable.
- Save provider metadata separately from transcript text.
- Do not commit raw responses.

推荐做法：endpoint 和 API key 只放配置或环境变量；保存经过脱敏的 metadata 和规范化 transcript artifact；raw response 不进仓库；repair 输出按 patch 处理；付费 retry 限次，并在 repair 后重新运行 coverage audit。

## LLM Editing / LLM 字幕校订

Any LLM may be used if it can preserve:

- Cue count.
- Cue index.
- Time axis.
- Mathematical notation.
- Instructor style.

LLM 字幕校订的关键不是“重写得更像教材”，而是在保留老师口语、推理过程、数学符号和 cue 结构的前提下，轻度修正常见 ASR 错误和标点可读性。

## Forced Alignment / 强制对齐

Primary aligner examples:

- Qwen-style forced aligner.
- stable-ts.
- Whisper token timestamps as fallback anchors.

The final write path must verify that text did not change.

强制对齐阶段只允许改 SRT 时间码，不允许改正文、cue 数、cue 顺序、数学符号、换行或样式标签。最终写入前后必须验证 text hash 和 cue count 不变。
