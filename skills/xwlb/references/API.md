# 新闻联播查询 API 参考文档

## Python 脚本 API

### XinwenLiuboFetcher 类

主要的新闻抓取器类。

#### 初始化

```python
from scripts.fetch_news import XinwenLiuboFetcher

# 创建抓取器实例(启用缓存)
fetcher = XinwenLiuboFetcher(cache_enabled=True)

# 创建抓取器实例(禁用缓存)
fetcher = XinwenLiuboFetcher(cache_enabled=False)
```

#### 方法

##### parse_date(date_str: str) -> datetime

解析日期字符串。

**参数:**
- `date_str`: 日期字符串,支持以下格式:
  - `2026-03-09` (标准格式)
  - `20260309` (紧凑格式)
  - `today` (今天)
  - `yesterday` (昨天)
  - `last week` (上周)

**返回:**
- `datetime`: 解析后的日期对象

**异常:**
- `ValueError`: 如果日期格式无法解析

**示例:**
```python
date = fetcher.parse_date("2026-03-09")
date = fetcher.parse_date("today")
```

---

##### fetch_news_list() -> List[Dict]

获取新闻列表。

**返回:**
- `List[Dict]`: 新闻文章列表,每项包含:
  - `date` (datetime): 新闻日期
  - `title` (str): 新闻标题
  - `url` (str): 新闻URL
  - `summary` (List[str]): 核心要点列表

**异常:**
- `Exception`: 如果网络请求失败

**示例:**
```python
articles = fetcher.fetch_news_list()
for article in articles:
    print(f"{article['date']}: {article['title']}")
```

---

##### fetch_full_content(url: str) -> str

获取新闻完整内容。

**参数:**
- `url`: 新闻页面URL

**返回:**
- `str`: 完整的新闻文字内容

**异常:**
- `Exception`: 如果网络请求失败

**示例:**
```python
full_content = fetcher.fetch_full_content("/article/20260309")
```

---

##### get_news_by_date(date: datetime) -> Optional[Dict]

获取指定日期的新闻。

**参数:**
- `date`: 日期对象

**返回:**
- `Dict`: 新闻数据,包含:
  - `date` (str): 日期字符串 (YYYY-MM-DD)
  - `title` (str): 标题
  - `summary` (List[str]): 核心要点
  - `full_content` (str): 完整内容
  - `url` (str): 新闻URL
- `None`: 如果未找到对应日期的新闻

**示例:**
```python
from datetime import datetime

news = fetcher.get_news_by_date(datetime(2026, 3, 9))
if news:
    print(news['title'])
    for item in news['summary']:
        print(f"- {item}")
```

---

##### get_news_by_range(start_date: datetime, end_date: datetime) -> List[Dict]

获取日期范围内的新闻。

**参数:**
- `start_date`: 开始日期
- `end_date`: 结束日期

**返回:**
- `List[Dict]`: 新闻数据列表,按日期降序排列

**示例:**
```python
from datetime import datetime, timedelta

end = datetime.now()
start = end - timedelta(days=7)

news_list = fetcher.get_news_by_range(start, end)
for news in news_list:
    print(f"{news['date']}: {len(news['summary'])} 条新闻")
```

---

##### format_output(news_data: Dict, output_format: str = 'summary') -> str

格式化输出新闻数据。

**参数:**
- `news_data`: 新闻数据字典
- `output_format`: 输出格式,可选值:
  - `'summary'`: 核心要点格式(默认)
  - `'full'`: 完整内容格式
  - `'json'`: JSON格式

**返回:**
- `str`: 格式化后的输出字符串

**示例:**
```python
news = fetcher.get_news_by_date(datetime.now())

# 核心要点格式
print(fetcher.format_output(news, 'summary'))

# 完整内容格式
print(fetcher.format_output(news, 'full'))

# JSON格式
print(fetcher.format_output(news, 'json'))
```

---

## 使用示例

### 示例 1: 查询今天的新闻

```python
from scripts.fetch_news import XinwenLiuboFetcher
from datetime import datetime

fetcher = XinwenLiuboFetcher()
news = fetcher.get_news_by_date(datetime.now())

if news:
    print(f"📺 {news['date']} 新闻联播")
    print("\n核心要点:")
    for item in news['summary']:
        print(f"  • {item}")
else:
    print("未找到今天的新闻")
```

### 示例 2: 查询最近一周的新闻

```python
from scripts.fetch_news import XinwenLiuboFetcher
from datetime import datetime, timedelta

fetcher = XinwenLiuboFetcher()

end_date = datetime.now()
start_date = end_date - timedelta(days=7)

news_list = fetcher.get_news_by_range(start_date, end_date)

for news in news_list:
    print(f"\n{news['date']}")
    print("-" * 60)
    for item in news['summary'][:3]:  # 只显示前3条
        print(f"  • {item}")
```

### 示例 3: 导出为JSON

```python
import json
from scripts.fetch_news import XinwenLiuboFetcher
from datetime import datetime

fetcher = XinwenLiuboFetcher()
news = fetcher.get_news_by_date(datetime.now())

if news:
    # 导出为JSON
    json_output = fetcher.format_output(news, 'json')

    # 保存到文件
    with open('news.json', 'w', encoding='utf-8') as f:
        f.write(json_output)

    print("已导出到 news.json")
```

### 示例 4: 批量处理

```python
from scripts.fetch_news import XinwenLiuboFetcher
from datetime import datetime, timedelta

fetcher = XinwenLiuboFetcher()

# 获取最近30天的新闻
end_date = datetime.now()
start_date = end_date - timedelta(days=30)

news_list = fetcher.get_news_by_range(start_date, end_date)

# 统计关键词出现频率
keywords = {}
for news in news_list:
    for item in news['summary']:
        words = item.split()
        for word in words:
            keywords[word] = keywords.get(word, 0) + 1

# 显示最常见的10个关键词
top_keywords = sorted(keywords.items(), key=lambda x: x[1], reverse=True)[:10]
for word, count in top_keywords:
    print(f"{word}: {count}次")
```

---

## 命令行接口

脚本也提供了命令行接口:

```bash
# 查询特定日期
python3 scripts/fetch_news.py --date 2026-03-09

# 查询最近7天
python3 scripts/fetch_news.py --days 7

# 查询日期范围
python3 scripts/fetch_news.py --start 2026-03-01 --end 2026-03-09

# 选择输出格式
python3 scripts/fetch_news.py --date today --format full
python3 scripts/fetch_news.py --date today --format json

# 禁用缓存
python3 scripts/fetch_news.py --date today --no-cache
```

---

## 性能考虑

1. **缓存**: 默认启用缓存可以显著提高性能
2. **批量查询**: 使用 `get_news_by_range()` 比多次调用 `get_news_by_date()` 更高效
3. **网络延迟**: 每次请求大约需要1-2秒
4. **并发**: 当前实现是同步的,大量查询时请考虑添加延迟避免被封禁

---

## 错误处理

所有网络相关的错误都会抛出 `Exception` 异常。建议在调用时使用 try-except:

```python
try:
    news = fetcher.get_news_by_date(datetime.now())
    if news:
        print(fetcher.format_output(news))
    else:
        print("未找到新闻")
except Exception as e:
    print(f"发生错误: {str(e)}")
```

详见 [错误处理指南](ERROR_HANDLING.md)。
