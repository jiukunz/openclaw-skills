# OpenClaw Skills 开发

这是一个用于开发 OpenClaw Skills 的工作区。OpenClaw Skills 是模块化、自包含的软件包,通过提供专门的知识、工作流和工具来扩展 OpenClaw 的能力。

## 📁 Skills 目录结构

每个 Skill 都是一个独立的目录,遵循以下结构:

```
skill-name/
├── SKILL.md          # 必需: YAML frontmatter + Markdown 操作指南
├── scripts/          # 可选: 可执行文件 (Python/Bash/etc.)
├── references/       # 可选: 详细文档和参考资料
└── assets/           # 可选: 模板、图标等输出文件
```

### 核心组件说明

#### 1. SKILL.md (必需)
Skill 的核心文件,包含两部分:

- **Frontmatter (YAML)**: 元数据字段
  - `name`: Skill 的唯一标识符 (必需)
  - `description`: 何时使用此 Skill (必需)
  - 其他可选字段: `emoji`, `requires`, `install` 等

- **Body (Markdown)**: 使用说明和指导
  - 快速开始指南
  - 常用命令示例
  - 何时使用/不使用
  - 最佳实践

#### 2. scripts/ (可选)
包含可执行代码,用于需要确定性可靠性或重复执行的任务。脚本可以在不加载到上下文窗口的情况下执行,节省 token。

#### 3. references/ (可选)
包含文档和参考资料,根据需要加载到上下文中。使 SKILL.md 保持精简,同时使详细信息可被发现。

#### 4. assets/ (可选)
包含不加载到上下文中但在输出中使用的文件,如模板、图像、图标、样板代码等。

## 🚀 快速开始

### 创建新 Skill

1. 在 `skills/` 目录下创建新文件夹:
```bash
mkdir skills/my-skill
cd skills/my-skill
touch SKILL.md
```

2. 编写 SKILL.md 文件:
```yaml
---
name: my-skill
description: "简短描述何时使用此 Skill。使用条件: (1) 条件A, (2) 条件B。不用于: 不相关任务。"
metadata:
  openclaw:
    emoji: "🎯"
    requires:
      bins: ["tool-cli"]
    install:
      - id: brew
        kind: brew
        formula: tool-cli
        bins: ["tool-cli"]
        label: "Install Tool CLI"
---

# My Skill

## Quick Start

基本使用说明...

## Common Commands

\`\`\`bash
# 示例 1
tool-cli command

# 示例 2
tool-cli other-command
\`\`\`

## When to Use

✅ **Use this skill when:**
- 条件 1
- 条件 2

❌ **Don't use this skill when:**
- 替代场景 1
- 替代场景 2
```

3. (可选) 添加支持资源:
```bash
mkdir scripts/    # 可执行代码
mkdir references/ # 参考文档
mkdir assets/     # 模板文件
```

## 📚 学习资源

- [创建自定义技能 | OpenClaw 官方文档](https://zread.ai/openclaw/openclaw/19-creating-custom-skills)
- [深入解析 OpenClaw 的 Skills 扩展系统](https://zhuanlan.zhihu.com/p/2006196534333694047)
- [OpenClaw Skills 使用指南](https://www.cnblogs.com/haohai9309/p/19675270)
- [Awesome OpenClaw Skills - 5400+ Skills 集合](https://github.com/VoltAgent/awesome-openclaw-skills)

## 🎯 最佳实践

1. **保持简洁**: 上下文窗口是共享资源,质疑每条信息是否必需
2. **渐进式披露**: 将详细内容移至 references/,仅在需要时加载
3. **适当自由度**: 根据任务要求选择高/中/低自由度
4. **避免辅助文档**: 不要创建 README.md、INSTALLATION_GUIDE.md 等
5. **脚本优先**: 对于需要可靠、重复执行的操作使用 scripts/

## 🔧 开发工作流

1. 规划 Skill 范围和功能
2. 创建 Skill 目录和 SKILL.md
3. 编写 frontmatter 元数据
4. 编写 markdown 使用说明
5. 添加可选的 scripts/references/assets
6. 测试 Skill 功能
7. 发布到 ClawHub (可选)

## 📖 示例 Skills

### 新闻联播查询 Skill ([xwlb](skills/xwlb/))

查询《新闻联播》文字版内容的 Skill,支持单日查询、时间段查询和多种输出格式。

**主要功能:**
- ✅ 查询特定日期的新闻联播内容
- ✅ 查询时间段的新闻汇总
- ✅ 核心要点摘要模式
- ✅ 完整内容模式
- ✅ JSON 格式输出

**快速使用:**
```bash
cd skills/xwlb

# 安装依赖
pip3 install -r scripts/requirements.txt

# 查询今天的新闻
python3 scripts/fetch_news.py --date today

# 查询特定日期
python3 scripts/fetch_news.py --date 2026-03-09

# 查询最近一周
python3 scripts/fetch_news.py --days 7
```

**文档:**
- [使用指南](skills/xwlb/USAGE.md)
- [API参考](skills/xwlb/references/API.md)
- [错误处理](skills/xwlb/references/ERROR_HANDLING.md)

**数据来源:** [每日新闻联播](http://mrxwlb.com)

## 🤝 贡献

欢迎提交 Issue 和 Pull Request!
