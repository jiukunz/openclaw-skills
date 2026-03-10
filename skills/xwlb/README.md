# 新闻联播查询 Skill

查询《新闻联播》文字版内容的 OpenClaw Skill,支持单日查询、时间段查询和多种输出格式。

## 📺 快速开始

```bash
# 查询今天的新闻
python3 scripts/fetch_news.py --date today

# 查询特定日期
python3 scripts/fetch_news.py --date 2026-03-09

# 查询最近一周
python3 scripts/fetch_news.py --days 7
```

## ✨ 主要功能

- ✅ 查询特定日期的新闻联播内容
- ✅ 查询时间段的新闻汇总
- ✅ 核心要点摘要模式
- ✅ 完整内容模式
- ✅ JSON 格式输出
- ✅ 智能缓存机制

## 📦 安装

```bash
pip3 install -r scripts/requirements.txt
```

## 📖 文档

- [使用指南](USAGE.md) - 详细的使用说明和示例
- [API参考](references/API.md) - Python API 文档
- [错误处理](references/ERROR_HANDLING.md) - 错误排查指南
- [SKILL.md](SKILL.md) - OpenClaw Skill 定义文件

## 🌐 数据来源

所有新闻内容来自 [每日新闻联播](http://mrxwlb.com)

## 📝 示例

### 核心要点模式 (默认)
```bash
$ python3 scripts/fetch_news.py --date 2026-03-09

📺 2026-03-09 新闻联播

【核心要点】
1. 十四届全国人大四次会议举行第二次全体会议
2. 习近平向葡萄牙新任总统塞古罗致贺电
3. 【凝心聚力真抓实干奋力实现"十五五"良好开局】...
...
```

### 完整内容模式
```bash
$ python3 scripts/fetch_news.py --date 2026-03-09 --format full
```

### JSON 格式
```bash
$ python3 scripts/fetch_news.py --date 2026-03-09 --format json
```

## 🔧 命令行参数

| 参数 | 说明 | 示例 |
|------|------|------|
| `--date` | 查询日期 | `2026-03-09`, `today`, `yesterday` |
| `--days` | 查询最近N天 | `7`, `30` |
| `--start` | 开始日期 | `2026-03-01` |
| `--end` | 结束日期 | `2026-03-09` |
| `--format` | 输出格式 | `summary`, `full`, `json` |
| `--no-cache` | 禁用缓存 | - |

## 💡 在 Python 中使用

```python
from scripts.fetch_news import XinwenLiuboFetcher
from datetime import datetime

fetcher = XinwenLiuboFetcher()
news = fetcher.get_news_by_date(datetime.now())

if news:
    for item in news['summary']:
        print(f"• {item}")
```

## ❓ 常见问题

**Q: 为什么查询不到今天的新闻?**
A: 新闻通常在每晚 19:00-21:00 更新,在此之前可能查询不到。

**Q: 支持查询哪些日期的新闻?**
A: 支持 2015 年至今的历史数据。

**Q: 如何获取完整内容?**
A: 使用 `--format full` 参数。

详见 [使用指南](USAGE.md)。

---

**License:** MIT
**数据来源:** [mrxwlb.com](http://mrxwlb.com)
