# B站视频转录 Skill

将B站视频自动转换为结构清晰、易读的 Markdown 文章。支持单个视频、合集和播放列表的批量处理。

## ✨ 功能特性

- 🎬 **视频下载**: 自动下载B站视频音频（yt-dlp）
- 🎤 **语音识别**: 使用 OpenAI Whisper 进行本地转录
- ✍️ **文本润色**: OpenClaw 自动润色，无需 API 密钥
- 📦 **批量处理**: 支持合集、播放列表的批量转录
- 🎯 **多模型选择**: base/medium/large 三种模型可选
- 📝 **Markdown 输出**: 生成结构化的 Markdown 文档

## 📋 系统要求

### 必需工具

- **Python 3.6+**
- **yt-dlp**: B站视频下载工具
- **ffmpeg**: 音频处理
- **openai-whisper**: OpenAI Whisper CLI

### 安装依赖

```bash
# 安装 yt-dlp
pip3 install yt-dlp

# 安装 Whisper
pip3 install openai-whisper

# 安装 ffmpeg (macOS)
brew install ffmpeg

# 安装 ffmpeg (Ubuntu/Debian)
sudo apt install ffmpeg
```

## 🚀 快速开始

### 方式 1: 在 OpenClaw 中使用（推荐）

直接告诉 OpenClaw：

```
"把B站这个视频转成文章 https://www.bilibili.com/video/BV1xx411c7mD"
```

OpenClaw 会自动完成：
1. 下载视频音频
2. Whisper 转录
3. 文本润色
4. 生成 Markdown

### 方式 2: 手动执行脚本

```bash
# 基础用法
python3 scripts/transcribe.py "https://www.bilibili.com/video/BV1xx411c7mD"

# 使用更准确的模型
python3 scripts/transcribe.py "URL" --model medium

# 批量处理播放列表
python3 scripts/transcribe.py "播放列表URL" --batch

# 指定输出目录
python3 scripts/transcribe.py "URL" --output ~/Documents
```

## 📖 使用示例

### 示例 1: 转录单个视频

```bash
python3 scripts/transcribe.py "https://www.bilibili.com/video/BV1xx411c7mD"
```

**输出**: `~/Downloads/视频标题_转录.md`

### 示例 2: 高质量转录

```bash
python3 scripts/transcribe.py "URL" --model large
```

**说明**: 使用 large 模型，准确度最高但速度最慢（约10倍时间）

### 示例 3: 批量处理合集

```bash
python3 scripts/transcribe.py "https://www.bilibili.com/list/..." --batch
```

**输出**: `~/Downloads/合集名称/` 下多个 Markdown 文件

### 示例 4: 转录特定播放列表

```bash
# 自动检测播放列表URL
python3 scripts/transcribe.py "https://www.bilibili.com/list/..."
```

## ⚙️ 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `url` | B站视频URL（必需） | - |
| `--model` | Whisper模型大小 | `base` |
| `--output` | 输出目录 | `~/Downloads` |
| `--batch` | 强制批量模式 | 自动检测 |

### Whisper 模型对比

| 模型 | 速度 | 准确度 | 适用场景 |
|------|------|--------|----------|
| `base` | 快（~2分钟/10分钟视频） | 良好 | 大多数场景 ✅ |
| `medium` | 中等 | 很好 | 重要内容 |
| `large` | 慢（10x时间） | 最好 | 极重要内容 |

## 📂 输出位置

### 单个视频
```
~/Downloads/视频标题_转录.md    # 润色后的 Markdown
~/Downloads/视频标题_原始.txt    # 原始转录文本
```

### 批量处理
```
~/Downloads/播放列表名称/
  ├── 视频1_转录.md
  ├── 视频1_原始.txt
  ├── 视频2_转录.md
  └── 视频2_原始.txt
```

## 🔄 工作流程

### 自动化流程（OpenClaw）

```
B站URL
  ↓
[1] 下载音频 (yt-dlp)
  ↓
[2] 语音转录 (Whisper)
  ↓
[3] 文本润色 (OpenClaw自动)
  ↓
[4] 保存 Markdown
```

### 手动执行流程

```bash
# 步骤 1: 下载和转录
python3 scripts/transcribe.py "URL"

# 步骤 2: 查看原始文本
cat ~/Downloads/视频标题_原始.txt

# 步骤 3: OpenClaw 自动润色
# （转录完成后自动触发）

# 步骤 4: 查看最终 Markdown
cat ~/Downloads/视频标题_转录.md
```

## ✍️ 润色说明

润色步骤由 OpenClaw 内置模型完成，具有以下特点：

- ✅ **无需 API 密钥**: 使用 OpenClaw 自带模型
- ✅ **自动触发**: 转录完成后自动润色
- ✅ **智能修正**:
  - 修正同音错别字（如"教育"→"交易"）
  - 补充标点符号
  - 理顺逻辑关系
  - 用列表呈现分点内容
  - 保持原意

## 📝 输出格式示例

### 输入视频
```
B站视频: "如何高效学习编程"
```

### 输出 Markdown
```markdown
# 如何高效学习编程

大家好，今天我们来聊聊如何高效学习编程。

## 1. 明确目标

首先，你需要明确自己的学习目标：
- 想成为前端工程师？
- 想做后端开发？
- 还是数据分析？

## 2. 制定计划

制定一个切实可行的学习计划：
- 每天学习1-2小时
- 理论与实践相结合
- 多做项目巩固知识

## 3. 持续实践

编程是一门实践性很强的技能...
```

## 🛠️ 技术架构

### 核心组件

- **yt-dlp**: 视频音频下载
- **ffmpeg**: 音频格式转换
- **openai-whisper**: 语音识别
- **OpenClaw**: 文本润色

### 文件结构

```
skills/bilibili-transcribe/
├── SKILL.md              # Skill 定义
├── README.md             # 使用说明
└── scripts/
    └── transcribe.py     # 核心脚本
```

## 🔧 常见问题

### Q1: 下载失败怎么办？

**A**: 检查以下几点：
- URL 是否有效
- 网络连接是否正常
- yt-dlp 是否需要更新：`pip3 install --upgrade yt-dlp`

### Q2: Whisper 报错？

**A**: 确认以下依赖：
```bash
# 检查 Whisper 安装
whisper --version

# 检查 ffmpeg 安装
ffmpeg -version

# 重新安装
pip3 install --upgrade openai-whisper
```

### Q3: 转录速度很慢？

**A**:
- 默认使用 `base` 模型，速度最快
- 如需更快速度，可考虑使用 GPU 版本的 Whisper
- 减少音频长度或分段处理

### Q4: 如何提高准确度？

**A**:
- 使用更大的模型：`--model medium` 或 `--model large`
- 确保音频质量清晰
- 避免背景噪音

### Q5: 输出目录权限问题？

**A**:
```bash
# 修改输出目录
python3 scripts/transcribe.py "URL" --output ~/Documents

# 或创建目录并设置权限
mkdir -p ~/Downloads/bilibili
chmod 755 ~/Downloads/bilibili
```

## 🎯 使用场景

### 适用场景

✅ **学习笔记**: 将教学视频转为文字笔记
✅ **内容归档**: 保存重要演讲、访谈内容
✅ **文档整理**: 批量处理系列视频
✅ **搜索索引**: 将视频内容转为可搜索文本

### 不适用场景

❌ **实时转录**: 需要实时字幕的场景
❌ **音频质量差**: 背景噪音大、口音重的视频
❌ **快速输出**: 需要即时结果的场景

## 📊 性能参考

| 视频长度 | base 模型 | medium 模型 | large 模型 |
|---------|-----------|-------------|------------|
| 10分钟 | ~2分钟 | ~5分钟 | ~20分钟 |
| 30分钟 | ~6分钟 | ~15分钟 | ~60分钟 |
| 60分钟 | ~12分钟 | ~30分钟 | ~120分钟 |

*注：实际时间取决于硬件配置*

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 🔗 相关链接

- [yt-dlp 文档](https://github.com/yt-dlp/yt-dlp)
- [OpenAI Whisper](https://github.com/openai/whisper)
- [ffmpeg 文档](https://ffmpeg.org/documentation.html)

---

**数据来源**: Bilibili (bilibili.com)
**提示**: 直接对 OpenClaw 说"把B站视频转成文章"即可使用！
