# 新闻联播 Skill 使用指南

## 概述

这是一个用于查询《新闻联播》文字版内容的 OpenClaw Skill,支持单日查询、时间段查询,并提供核心要点和完整内容两种输出格式。

## 功能特性

✅ **查询特定日期的新闻联播**
✅ **查询时间段的新闻汇总**
✅ **核心要点摘要模式**
✅ **完整内容模式**
✅ **JSON格式输出**
✅ **智能缓存机制**
✅ **友好的错误处理**

## 安装依赖

在使用此 Skill 之前,需要安装 Python 依赖包:

```bash
# 进入 Skill 目录
cd skills/xwlb

# 安装依赖
pip3 install -r scripts/requirements.txt
```

或手动安装:

```bash
pip3 install requests beautifulsoup4
```

## 快速开始

### 1. 查询今天的新闻联播

```bash
python3 scripts/fetch_news.py --date today
```

### 2. 查询特定日期的新闻

```bash
# 标准日期格式
python3 scripts/fetch_news.py --date 2026-03-09

# 紧凑日期格式
python3 scripts/fetch_news.py --date 20260309
```

### 3. 查询最近一周的新闻

```bash
python3 scripts/fetch_news.py --days 7
```

### 4. 查询日期范围的新闻

```bash
python3 scripts/fetch_news.py --start 2026-03-01 --end 2026-03-09
```

## 输出格式

### 核心要点格式 (默认)

只显示新闻的主要条目,适合快速浏览:

```bash
python3 scripts/fetch_news.py --date 2026-03-09
```

输出示例:
```
📺 2026-03-09 新闻联播

【核心要点】
1. 十四届全国人大四次会议举行第二次全体会议
2. 习近平向葡萄牙新任总统塞古罗致贺电
3. 【凝心聚力真抓实干奋力实现"十五五"良好开局】...
...

完整内容: http://mrxwlb.com/20260309/
```

### 完整内容格式

显示新闻联播的完整文字版:

```bash
python3 scripts/fetch_news.py --date 2026-03-09 --format full
```

### JSON 格式

以结构化 JSON 格式输出,便于程序处理:

```bash
python3 scripts/fetch_news.py --date 2026-03-09 --format json
```

输出示例:
```json
{
  "date": "2026-03-09",
  "title": "2026年03月09日新闻联播文字版",
  "summary": [
    "十四届全国人大四次会议举行第二次全体会议",
    "习近平向葡萄牙新任总统塞古罗致贺电",
    "..."
  ],
  "full_content": "完整的文字版内容...",
  "url": "http://mrxwlb.com/20260309/"
}
```

## 高级用法

### 禁用缓存

默认情况下,脚本会缓存已获取的内容以提高性能。如需禁用缓存:

```bash
python3 scripts/fetch_news.py --date today --no-cache
```

### 导出为文件

将查询结果保存到文件:

```bash
# JSON 格式导出
python3 scripts/fetch_news.py --date today --format json > news.json

# 文本格式导出
python3 scripts/fetch_news.py --date today --format full > news.txt
```

### 在 Python 代码中使用

```python
from scripts.fetch_news import XinwenLiuboFetcher
from datetime import datetime

# 创建抓取器实例
fetcher = XinwenLiuboFetcher()

# 获取今天的新闻
news = fetcher.get_news_by_date(datetime.now())

if news:
    print(f"标题: {news['title']}")
    print(f"\n核心要点:")
    for item in news['summary']:
        print(f"  • {item}")
else:
    print("未找到今天的新闻")
```

## 日期格式支持

支持多种日期格式输入:

| 格式 | 示例 | 说明 |
|------|------|------|
| 标准格式 | `2026-03-09` | 推荐格式,清晰易读 |
| 紧凑格式 | `20260309` | 无分隔符的数字 |
| 特殊关键字 | `today` | 今天 |
| 特殊关键字 | `yesterday` | 昨天 |
| 特殊关键字 | `last week` | 上周 |

## 常见问题

### Q1: 为什么查询不到今天的新闻?

**A:** 新闻联播通常在每晚 19:00-21:00 之间更新,在此之前可能查询不到。建议:

- 稍后重试
- 查询昨天的新闻: `python3 scripts/fetch_news.py --date yesterday`
- 查看网站确认: http://mrxwlb.com

### Q2: 如何获取历史新闻?

**A:** 网站提供从 2015 年至今的历史数据,可以直接查询:

```bash
# 查询2020年1月1日的新闻
python3 scripts/fetch_news.py --date 2020-01-01
```

### Q3: 为什么某些日期没有新闻?

**A:** 可能的原因:

- 节假日停播
- 特殊情况导致节目暂停
- 数据缺失

**建议:** 尝试查询前后日期的新闻。

### Q4: 如何批量处理多天的新闻?

**A:** 使用时间段查询功能:

```bash
# 查询最近30天的新闻
python3 scripts/fetch_news.py --days 30
```

或在 Python 代码中:

```python
from datetime import datetime, timedelta
from scripts.fetch_news import XinwenLiuboFetcher

fetcher = XinwenLiuboFetcher()

end_date = datetime.now()
start_date = end_date - timedelta(days=30)

news_list = fetcher.get_news_by_range(start_date, end_date)

# 处理每一条新闻
for news in news_list:
    print(f"{news['date']}: {len(news['summary'])} 条新闻")
```

### Q5: 脚本运行缓慢怎么办?

**A:** 优化建议:

1. **启用缓存** (默认已启用)
2. **减少重复查询**
3. **使用批量查询代替多次单独查询**

```bash
# 不推荐: 多次单独查询
python3 scripts/fetch_news.py --date 2026-03-01
python3 scripts/fetch_news.py --date 2026-03-02
python3 scripts/fetch_news.py --date 2026-03-03

# 推荐: 批量查询
python3 scripts/fetch_news.py --start 2026-03-01 --end 2026-03-03
```

## 性能说明

| 操作 | 预计时间 | 说明 |
|------|---------|------|
| 单日查询 | 2-3秒 | 首次查询,包含网络请求 |
| 单日查询 (缓存) | <1秒 | 已缓存数据 |
| 时间段查询 (7天) | 5-10秒 | 取决于网络速度 |
| 时间段查询 (30天) | 20-30秒 | 大量数据请求 |

## 错误处理

脚本包含完善的错误处理机制:

### 网络错误

```
错误: 获取新闻列表失败: ConnectionError
```

**解决方案:**
- 检查网络连接
- 确认网站可访问: http://mrxwlb.com
- 稍后重试

### 日期格式错误

```
无法解析日期: invalid-date
```

**解决方案:**
- 使用正确的日期格式 (见上表)
- 检查日期值是否有效 (如 2026-02-30 无效)

### 未找到新闻

```
未找到 2026-03-09 的新闻联播内容
```

**解决方案:**
- 尝试前后日期
- 查看网站确认数据是否可用

## 进阶示例

### 示例 1: 每日自动获取新闻并保存

创建定时任务,每天自动获取新闻:

```bash
# 添加到 crontab
0 20 * * * cd /path/to/skills/xwlb && python3 scripts/fetch_news.py --date today --format json > news_$(date +\%Y\%m\%d).json
```

### 示例 2: 统计关键词出现频率

```python
from scripts.fetch_news import XinwenLiuboFetcher
from datetime import datetime, timedelta
from collections import Counter

fetcher = XinwenLiuboFetcher()
end_date = datetime.now()
start_date = end_date - timedelta(days=30)

news_list = fetcher.get_news_by_range(start_date, end_date)

# 提取所有关键词
all_keywords = []
for news in news_list:
    all_keywords.extend(news['summary'])

# 统计词频
word_count = Counter()
for item in all_keywords:
    words = item.split()
    word_count.update(words)

# 显示最常见的10个词
for word, count in word_count.most_common(10):
    print(f"{word}: {count}次")
```

### 示例 3: 生成每日新闻摘要报告

```python
from scripts.fetch_news import XinwenLiuboFetcher
from datetime import datetime

fetcher = XinwenLiuboFetcher()
news = fetcher.get_news_by_date(datetime.now())

if news:
    report = f"""
# 每日新闻摘要 - {news['date']}

## 核心要点 ({len(news['summary'])}条)

"""

    for i, item in enumerate(news['summary'], 1):
        report += f"{i}. {item}\n"

    report += f"\n[查看完整内容]({news['url']})"

    print(report)

    # 保存到文件
    with open('daily_summary.md', 'w', encoding='utf-8') as f:
        f.write(report)
```

## 技术支持

如有问题或建议:

1. 查看 [API参考文档](references/API.md)
2. 查看 [错误处理指南](references/ERROR_HANDLING.md)
3. 访问 [新闻联播网站](http://mrxwlb.com)
4. 检查脚本日志输出

## 更新日志

### v1.0.0 (2026-03-10)

- ✨ 初始版本发布
- ✅ 支持单日查询
- ✅ 支持时间段查询
- ✅ 支持多种输出格式
- ✅ 智能缓存机制
- ✅ 完善的错误处理

---

**数据来源:** [每日新闻联播](http://mrxwlb.com)
