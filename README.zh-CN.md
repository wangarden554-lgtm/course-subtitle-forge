# course-subtitle-forge / 课程字幕工坊

一个用于长视频课程字幕处理的 Codex Skill / 自动化模板，支持批量 ASR、失败补漏、完整性审计、定点修复、LLM 字幕优化、NAS 同步、强制对齐时间轴校准和最终 hash 验证。

这个仓库不包含任何课程视频、私有字幕、raw ASR response、模型调用日志、API key 或个人路径。它只提供可复用的工程方法、prompt 模板、安全规则、schema、脚本骨架和虚构示例。

Languages: [English](README.md) | [简体中文](README.zh-CN.md)

## 制作新字幕：推荐入口（2026-09）

用户实际看课确认可用的流程是：**Whisper 原生时间 → MiMo 正文 → 局部映射 → GPT 保守校订 → 独立 SRT**。

- [完整操作规程、参数与验收清单](docs/watchable-subtitle-workflow.md)
- [下次可直接交给 Codex 的执行提示词](prompts/09_watchable_subtitle_production.md)

先用这条路线完成一集并实际播放验收。下面的批处理、既有字幕强制对齐和 NAS 同步是其他任务的工具；不应自动接入本路线。此入口提供可复用规程与提示词，尚无一键生产脚本。

## 适用场景

- 你拥有或被授权处理长视频课程。
- 你需要可断点续跑的批量 ASR 和失败恢复流程。
- 你需要在 LLM 字幕优化前确认转录 coverage 完整。
- 你需要把最终 SRT 安全同步到 NAS 或另一棵文件树。
- 你需要在保持字幕正文不变的前提下，校准 SRT 时间轴。

## 不适用场景

- 下载、破解或分发未授权课程内容。
- 发布第三方版权字幕或私有转录文本。
- 用旧字幕正文伪造 ASR coverage。
- 用一个全局固定偏移替代局部时间轴漂移校准。
- 没有计划、备份、原子替换和 hash 验证就直接覆盖文件。

## 原有批处理流程

```mermaid
flowchart LR
  A["课程视频"] --> B["批量 ASR"]
  B --> C["失败重试"]
  C --> D["完整性审计"]
  D --> E{"有缺口?"}
  E -- 有 --> F["定点缺口修复"]
  F --> D
  E -- 无 --> G["LLM 字幕校订"]
  G --> H["SRT 同步计划"]
  H --> I["备份 + 原子替换"]
  I --> J["强制对齐"]
  J --> K["最终验证"]
```

核心思想：先只读审计，再执行模型任务；不要只相信 manifest，要重建 coverage；repair 是 patch，不是完整转录；最终写入前必须有 plan、backup、atomic replace 和 hash verify。

## 快速开始

```bash
git clone <your-fork-url> course-subtitle-forge
cd course-subtitle-forge
python -m pytest tests
cp config.example.yaml config.yaml
cp .env.example .env
```

然后编辑 `config.yaml`，填写你有权处理的本地路径。API key 请放到 `.env` 或系统密钥管理器，不要提交到 git。

## 配置说明

`config.example.yaml` 中的主要配置：

- `project_root`：状态、报告、缓存和输出目录。
- `course_root`：本地课程目录，包含视频和 SRT。
- `nas_course_root`：可选 NAS 目标目录。
- `scope`：纳入、排除和起始边界规则。
- `asr`：ASR provider、模型、chunk 长度、overlap 和并发。
- `llm_editing`：LLM 字幕优化模型和 cue 保护策略。
- `alignment`：强制对齐主模型、fallback 模型和窗口配置。
- `safety`：dry-run、备份、原子替换、hash 验证和视频不可变规则。

## 原有批处理步骤

1. 先做只读 inventory 和 scope 检查。
2. 从并发 1 开始批量 ASR，直到 provider 和本机资源稳定。
3. 将 official success、retry success、transport retry、paid retry、repair patch 和 final gap repair 合并为一个完整 coverage audit。
4. 只修复真实缺口，repair 文件只作为 patch。
5. 只在 coverage 完整后进行 LLM 字幕校订。
6. 写入本地或 NAS 前先生成 SRT sync plan。
7. 替换前备份每个目标文件。
8. 强制对齐时验证字幕正文不变。
9. 最终验证 cue count、text hash、timeline hash、本地 hash、NAS hash 和临时文件清理。

## 安全注意事项

- 本项目不提供或分发任何课程内容。
- 用户必须确保自己有权处理相关视频和字幕。
- 默认流程不会上传音频或字幕到云端。
- API key 必须通过 `.env` 或系统密钥管理注入。
- 所有写入操作都应遵循：生成 plan、备份、原子替换、hash 验证。
- NAS 同步不要使用 `rsync --delete`，除非你单独生成并审查删除计划。
- 永远不要修改视频文件。

## 支持的模型后端

所有模型后端都是可配置的。常见选择：

- ASR：Mimo-compatible ASR、OpenAI-compatible 本地或远程 ASR、Whisper 或其他后端。
- LLM 字幕优化：能够保持 cue 数和时间轴的 API 或本地 LLM。
- 强制对齐：Qwen-style forced aligner、stable-ts、Whisper anchors 或其他本地 aligner。

### Mimo ASR 说明

Mimo ASR 值得作为课程转录的重点后端评估。它在困难课堂音频上表现尤其亮眼：即使录音音质较差，内容中混有中文、英文术语、数学公式和希腊字母符号，也可能产生非常准确的转录结果。

这让它不只适合首轮批量 ASR，也适合完整性审计后的定点缺口修复：当某个小范围缺口需要高质量恢复时，可以只对那段音频做小范围调用，再把结果作为 repair patch 纳入 coverage audit。

使用 Mimo 或任何外部 ASR provider 时仍要遵守安全边界：endpoint 和 key 走环境变量，raw response 不进仓库，付费 retry 要限次，最终 coverage 以 audit 阶段重建结果为准。

## 断点续跑设计

长任务建议持久化：

- `state/completed.jsonl`
- `state/progress.json`
- `state/coverage_audit.json`
- `state/repair_index.json`
- `state/sync_plan.json`
- `state/alignment_summary.json`

每个 task key 应该由相对课程路径加 chunk 或 cue 范围稳定生成。重启后先读 state、核对输入 hash，再跳过已完整验证的任务。

## NAS 同步安全策略

NAS 写入必须是单独阶段：

- 配置或发现唯一目标目录。
- 生成 sync plan，并在路径歧义时停止。
- 只备份会被替换的文件。
- 在目标文件系统写临时文件。
- 验证临时文件 SHA-256 等于源文件。
- 原子 rename。
- 重新读取目标文件并比较本地/NAS hash。
- 不修改视频。

## 强制对齐策略

强制对齐必须保持最终字幕正文完全不变：

- 不改 cue 文本。
- 不新增、删除、合并或拆分 cue。
- 使用局部音频窗口，而不是整集全局 offset。
- 高置信声学 anchor 可直接采用。
- 低置信窗口通过 stable fallback 或 anchor interpolation 处理。
- 拒绝任何改变 cue 文本、cue 数、cue 顺序或产生时间倒退的候选。

## 常见问题

**这个仓库包含课程数据吗？**  
不包含。它只包含代码、prompt、schema 和虚构示例。

**可以使用云端 ASR 吗？**  
可以，但前提是你的版权授权和数据策略允许。请显式配置 provider，并确保 key 不进 git。

**可以自动同步到 NAS 吗？**  
可以，但必须先生成计划、备份旧文件、原子替换并做 hash 验证。

**可以直接做全局字幕偏移吗？**  
只有在确认全片是统一偏移时才适合。这个模板主要处理局部漂移，全局 offset 通常不安全。

## 许可证

代码使用 MIT License。用户自行负责其处理的视频、字幕、转录文本和模型输出的版权合规。
