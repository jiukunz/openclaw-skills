---
name: bilibili-transcribe
description: 将B站视频转录为结构清晰的Markdown文章。支持单个视频、合集、播放列表。触发场景：(1) 用户要求"把B站视频转成文章" (2) "转录B站视频并整理" (3) 提供B站URL并要求文字版 (4) 需要从B站视频提取文字内容。工作流：yt-dlp下载 → Whisper本地转录(fp16=False) → OpenClaw润色(无需API密钥) → Markdown输出。
---

# B站视频转录

将B站视频转换为结构清晰、易读的Markdown文章。润色步骤由OpenClaw自动完成，无需额外API密钥。

## 工作流程

### 自动化流程（推荐）

当用户提供B站URL时，我会自动完成以下步骤：

1. **下载音频**（yt-dlp）
   - 只下载音频（节省时间空间）
   - 格式：WAV（Whisper要求）

2. **语音转录**（Whisper）
   - 默认：base模型
   - 可选：medium / large
   - 强制：fp16=False（提高准确度）
   - 语言：中文

3. **文本润色**（OpenClaw自动完成）
   - 修正同音错别字
   - 补充标点符号
   - 理顺逻辑关系
   - 分点内容用列表呈现
   - 保持原意
   - **无需API密钥**

4. **保存Markdown**
   - 标题：视频标题
   - 内容：润色后的文本

### 手动执行脚本

如果需要手动控制，可以先运行脚本下载和转录：

```bash
# 基础用法（单个视频）
python3 ~/.openclaw/skills/bilibili-transcribe/scripts/transcribe.py "B站URL"

# 使用更大模型（更准确，但更慢）
python3 ~/.openclaw/skills/bilibili-transcribe/scripts/transcribe.py "B站URL" --model large

# 批量处理播放列表
python3 ~/.openclaw/skills/bilibili-transcribe/scripts/transcribe.py "播放列表URL" --batch
```

脚本会输出原始文本文件（`*_原始.txt`），然后我会自动读取并进行润色。

## 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `url` | B站视频URL（必需） | - |
| `--model` | Whisper模型：base/medium/large | base |
| `--output` | 输出目录 | ~/Downloads |
| `--batch` | 强制批量模式 | 自动检测 |

## 常见场景

### 场景1：单个视频转文章
```
用户：帮我把这个B站视频转成文章 https://www.bilibili.com/video/XXXXXXXXX
操作：
  1. 运行脚本下载和转录
  2. 读取原始文本
  3. GLM-5润色
  4. 保存Markdown
输出：~/Downloads/视频标题_转录.md
```

### 场景2：高质量转录
```
用户：这个视频很重要，用最好的模型转录
操作：python3 transcribe.py "URL" --model large
输出：更准确的转录结果（但耗时较长）
```

### 场景3：播放列表批量处理
```
用户：把这个合集的所有视频都转成文字
操作：python3 transcribe.py "合集URL" --batch
输出：~/Downloads/合集名称/ 下多个Markdown文件
```

## 输出位置

- **单个视频**：`~/Downloads/视频标题_转录.md`
- **批量处理**：`~/Downloads/播放列表名/视频标题_转录.md`
- **原始文本**：`~/Downloads/视频标题_原始.txt`（润色前）

## 润色说明

润色步骤由OpenClaw的内置模型完成，具有以下特点：

- **无需API密钥**：使用OpenClaw自带模型
- **自动触发**：转录完成后自动润色
- **质量保证**：
  - 修正同音错别字（如"教育"→"交易"）
  - 补充标点符号
  - 理顺逻辑关系
  - 用列表呈现分点内容
  - 保持原意

## 依赖要求

确保已安装：
- `yt-dlp`：下载工具
- `openai-whisper`：OpenAI Whisper CLI（`pip install openai-whisper`）
- `ffmpeg`：音频处理

## 性能建议

| 模型 | 速度 | 准确度 | 适用场景 |
|------|------|--------|----------|
| base | 快（~2分钟/10分钟视频） | 良好 | 大多数场景 |
| medium | 中等 | 很好 | 重要内容 |
| large | 慢（10x时间） | 最好 | 极重要内容 |

## 错误处理

如果遇到问题：

1. **下载失败**：检查URL是否有效、网络连接
2. **Whisper报错**：确认已安装 `openai-whisper` 和 `ffmpeg`
3. **权限问题**：确认对输出目录有写权限

## 输出示例

```markdown
# 如何高效学习编程

大家好，今天我们来聊聊如何高效学习编程。

## 1. 明确目标

首先，你需要明确自己的学习目标：
- 想成为前端工程师？
- 想做后端开发？
- 还是数据分析？

## 2. 制定计划

制定一个切实可行的学习计划...

（后续内容）
```

---

**提示**：直接对我说"把B站这个视频转成文章"即可，我会自动完成整个流程！
