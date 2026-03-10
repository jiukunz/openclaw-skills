# 发布版本说明

## 当前版本: v1.0.0

**发布日期:** 2026-03-10
**Skill 名称:** xwlb (新闻联播查询)
**数据来源:** [每日新闻联播](http://mrxwlb.com)

## 📦 版本内容

### 包含文件

```
dist/xwlb/
├── SKILL.md                    # Skill 定义文件（必需）
├── scripts/                    # 可执行脚本
│   ├── fetch_news.py           # 核心查询脚本（必需）
│   └── requirements.txt        # Python 依赖列表
└── references/                 # 参考文档（可选）
    ├── USAGE.md                # 完整使用指南
    ├── API.md                  # Python API 文档
    └── ERROR_HANDLING.md       # 错误处理指南
```

### 已移除的文件（开发文档）

以下文件仅保留在开发目录中，不包含在发布包内：

- `README.md` - Skill 说明（不需要，OpenClaw 最佳实践）
- `TEST_REPORT.md` - 测试报告（开发文档）
- `scripts/debug_fetch.py` - 调试脚本（开发工具）

## ✨ 功能特性

- ✅ 查询特定日期的新闻联播内容
- ✅ 查询时间段的新闻汇总
- ✅ 核心要点摘要模式
- ✅ 完整内容模式
- ✅ JSON 格式输出
- ✅ 智能缓存机制
- ✅ 完善的错误处理

## 🔧 系统要求

- Python 3.6+
- pip3
- 依赖包:
  - requests>=2.31.0
  - beautifulsoup4>=4.12.0

## 📊 测试状态

✅ 所有功能测试通过（详见 `../skills/xwlb/TEST_REPORT.md`）

- ✅ 单日查询
- ✅ 时间段查询
- ✅ 多种输出格式
- ✅ 日期格式解析
- ✅ 错误处理
- ✅ 网站连接
- ✅ HTML解析

## 🚀 安装方式

### 方式 1: 使用安装脚本（推荐）

```bash
cd dist
./install.sh
```

### 方式 2: 手动安装

```bash
# 复制到 OpenClaw Skills 目录
cp -r xwlb /path/to/openclaw/skills/

# 安装依赖
pip3 install -r xwlb/scripts/requirements.txt
```

### 方式 3: 符号链接

```bash
# 在 OpenClaw 的 skills 目录中创建符号链接
ln -s /path/to/015_OpenClaw-Skills-Dev/dist/xwlb /path/to/openclaw/skills/xwlb
```

## 📝 使用示例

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

## 🔄 更新记录

### v1.0.0 (2026-03-10)

**初始发布版本**

- ✨ 实现核心查询功能
- ✨ 支持多种日期格式
- ✨ 支持多种输出格式
- ✨ 添加智能缓存
- ✨ 完善错误处理
- 📝 编写完整文档
- ✅ 通过全面测试

## 🐛 已知问题

无

## 📞 支持

- **完整文档:** 参见 `references/` 目录
- **源代码:** `../skills/xwlb/`
- **数据来源:** [每日新闻联播](http://mrxwlb.com)

## 📄 许可证

MIT License

---

**发布说明:** 此版本遵循 OpenClaw Skills 标准规范，只包含必要文件，适合直接安装使用。
