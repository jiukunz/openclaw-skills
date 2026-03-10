# OpenClaw Skills 发布包

这是用于 OpenClaw 安装的 Skills 发布包，包含干净的可发布版本。

## 📦 包含的 Skills

### 新闻联播查询 Skill (xwlb)

查询《新闻联播》文字版内容的 Skill，支持单日查询、时间段查询和多种输出格式。

**功能特性:**
- ✅ 查询特定日期的新闻联播内容
- ✅ 查询时间段的新闻汇总
- ✅ 核心要点摘要模式
- ✅ 完整内容模式
- ✅ JSON 格式输出

## 🚀 安装方法

### 方法 1: 复制到 OpenClaw Skills 目录

```bash
# 复制 Skill 到 OpenClaw 的 skills 目录
cp -r xwlb /path/to/openclaw/skills/

# 完成！
```

### 方法 2: 符号链接（开发环境）

```bash
# 在 OpenClaw 的 skills 目录中创建符号链接
ln -s /path/to/015_OpenClaw-Skills-Dev/dist/xwlb /path/to/openclaw/skills/xwlb
```

### 方法 3: ClawHub 安装（如果已发布）

```bash
# 使用 OpenClaw CLI 安装
openclaw skills install xwlb
```

## 📋 安装前准备

### 系统要求

- Python 3.6+
- pip3

### 安装 Python 依赖

```bash
cd xwlb
pip3 install -r scripts/requirements.txt
```

或手动安装：

```bash
pip3 install requests>=2.31.0 beautifulsoup4>=4.12.0
```

## ✅ 验证安装

安装完成后，验证 Skill 是否正常工作：

```bash
cd xwlb

# 查询最近的新闻
python3 scripts/fetch_news.py --date yesterday

# 如果看到新闻内容，说明安装成功！
```

## 📖 使用示例

```bash
cd xwlb

# 查询今天的新闻
python3 scripts/fetch_news.py --date today

# 查询特定日期
python3 scripts/fetch_news.py --date 2026-03-09

# 查询最近一周
python3 scripts/fetch_news.py --days 7

# 获取完整内容
python3 scripts/fetch_news.py --date 2026-03-09 --format full

# 导出JSON格式
python3 scripts/fetch_news.py --date 2026-03-09 --format json
```

## 📚 文档

每个 Skill 包含详细的参考文档：

- **SKILL.md** - Skill 定义和快速开始
- **references/USAGE.md** - 完整使用指南
- **references/API.md** - Python API 文档
- **references/ERROR_HANDLING.md** - 错误处理指南

## 🔧 目录结构

```
xwlb/
├── SKILL.md                    # Skill 定义文件（必需）
├── scripts/                    # 可执行脚本
│   ├── fetch_news.py           # 核心查询脚本
│   └── requirements.txt        # Python 依赖
└── references/                 # 参考文档
    ├── USAGE.md                # 使用指南
    ├── API.md                  # API 文档
    └── ERROR_HANDLING.md       # 错误处理
```

## 🎯 Skill 规范说明

此发布包遵循 OpenClaw Skills 标准规范：

- ✅ **SKILL.md**: 包含 YAML frontmatter 和 Markdown 内容
- ✅ **scripts/**: 可执行代码，不加载到上下文
- ✅ **references/**: 详细文档，按需加载
- ✅ **简洁**: 只包含必要文件，无冗余文档

## 📝 开发与源代码

完整的源代码和开发文档位于：
```
../skills/xwlb/
```

包含：
- 开发调试脚本
- 测试报告
- 完整的 README
- 示例代码

## 🤝 贡献

如需贡献或报告问题，请访问主项目目录。

## 📄 许可

MIT License

---

**数据来源:** [每日新闻联播](http://mrxwlb.com)
