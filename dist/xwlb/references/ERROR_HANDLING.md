# 错误处理指南

本文档详细说明 `fetch_news.py` 脚本的错误处理机制和最佳实践。

## 常见错误类型

### 1. 网络连接错误

**错误信息:**
```
获取新闻列表失败: ConnectionError或 HTTP错误
```

**原因:**
- 网络连接不可用
- 网站服务器无响应
- 防火墙阻止连接

**解决方案:**
```python
import time
from scripts.fetch_news import XinwenLiuboFetcher

fetcher = XinwenLiuboFetcher()

max_retries = 3
for attempt in range(max_retries):
    try:
        news = fetcher.get_news_by_date(datetime.now())
        break
    except Exception as e:
        if attempt < max_retries - 1:
            wait_time = 2 ** attempt  # 指数退避
            print(f"连接失败,{wait_time}秒后重试...")
            time.sleep(wait_time)
        else:
            print(f"连接失败,已重试{max_retries}次")
            raise
```

### 2. 日期解析错误

**错误信息:**
```
无法解析日期: invalid-date
```

**原因:**
- 日期格式不正确
- 日期值无效(如2026-02-30)

**解决方案:**
```python
from scripts.fetch_news import XinwenLiuboFetcher

fetcher = XinwenLiuboFetcher()

# 验证日期格式
def safe_parse_date(date_str):
    try:
        return fetcher.parse_date(date_str)
    except ValueError as e:
        print(f"日期格式错误: {date_str}")
        print("支持的格式: 2026-03-09, 20260309, today, yesterday")
        return None

# 使用验证后的日期
date = safe_parse_date("2026-03-09")
if date:
    news = fetcher.get_news_by_date(date)
```

### 3. 新闻内容不存在

**症状:**
```
未找到 2026-03-09 的新闻联播内容
```

**原因:**
- 该日期没有新闻(节假日停播)
- 日期过于久远
- 网站数据不完整

**解决方案:**
```python
from datetime import datetime, timedelta
from scripts.fetch_news import XinwenLiuboFetcher

fetcher = XinwenLiuboFetcher()

def get_news_with_fallback(target_date):
    # 尝试获取目标日期的新闻
    news = fetcher.get_news_by_date(target_date)

    if not news:
        print(f"未找到{target_date.strftime('%Y-%m-%d')}的新闻")

        # 尝试前后3天
        for offset in [-1, 1, -2, 2, -3, 3]:
            fallback_date = target_date + timedelta(days=offset)
            news = fetcher.get_news_by_date(fallback_date)
            if news:
                print(f"找到{fallback_date.strftime('%Y-%m-%d')}的新闻作为替代")
                break

    return news

news = get_news_with_fallback(datetime(2026, 3, 9))
```

### 4. HTML解析错误

**错误信息:**
```
获取完整内容失败: 解析错误
```

**原因:**
- 网站HTML结构变化
- 页面内容格式异常

**解决方案:**
```python
from scripts.fetch_news import XinwenLiuboFetcher

fetcher = XinwenLiuboFetcher()

try:
    news = fetcher.get_news_by_date(datetime.now())
    if news and not news.get('full_content'):
        print("警告: 无法获取完整内容,仅显示核心要点")
        # 仍然可以使用 summary
        for item in news['summary']:
            print(f"• {item}")
except Exception as e:
    print(f"解析失败: {str(e)}")
    # 降级处理:直接访问网站
    print(f"请访问 {fetcher.CATEGORY_URL} 查看最新内容")
```

### 5. 权限错误

**错误信息:**
```
错误: 缺少必要的依赖包
```

**原因:**
- 未安装Python依赖包

**解决方案:**
```bash
# 安装依赖
pip install -r scripts/requirements.txt

# 或者单独安装
pip install requests beautifulsoup4
```

---

## 最佳实践

### 1. 使用try-except包装所有调用

```python
from scripts.fetch_news import XinwenLiuboFetcher
from datetime import datetime

def fetch_news_safe(date_str):
    fetcher = XinwenLiuboFetcher()

    try:
        # 解析日期
        date = fetcher.parse_date(date_str)

        # 获取新闻
        news = fetcher.get_news_by_date(date)

        if news:
            return fetcher.format_output(news)
        else:
            return f"未找到{date.strftime('%Y-%m-%d')}的新闻"

    except ValueError as e:
        return f"日期错误: {str(e)}"
    except Exception as e:
        return f"网络错误: {str(e)}"
```

### 2. 提供友好的错误提示

```python
from scripts.fetch_news import XinwenLiuboFetcher
from datetime import datetime

def get_news_with_user_friendly_errors(date_str):
    fetcher = XinwenLiuboFetcher()

    try:
        date = fetcher.parse_date(date_str)
    except ValueError:
        return f"""
❌ 日期格式错误: {date_str}

✅ 支持的格式:
   • 2026-03-09 (标准格式)
   • 20260309 (紧凑格式)
   • today (今天)
   • yesterday (昨天)

请使用正确的格式重试。
"""

    try:
        news = fetcher.get_news_by_date(date)

        if not news:
            return f"""
❌ 未找到 {date.strftime('%Y-%m-%d')} 的新闻

可能的原因:
   • 该日期新闻未更新
   • 节假日停播
   • 日期过于久远

建议:
   • 尝试查询前后日期
   • 访问 {fetcher.CATEGORY_URL} 查看
"""

        return fetcher.format_output(news)

    except Exception as e:
        return f"""
❌ 获取新闻失败: {str(e)}

建议:
   • 检查网络连接
   • 稍后重试
   • 访问 {fetcher.CATEGORY_URL}
"""
```

### 3. 实现日志记录

```python
import logging
from scripts.fetch_news import XinwenLiuboFetcher
from datetime import datetime

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='news_fetcher.log'
)

logger = logging.getLogger(__name__)

def fetch_with_logging(date_str):
    fetcher = XinwenLiuboFetcher()

    logger.info(f"开始获取 {date_str} 的新闻")

    try:
        date = fetcher.parse_date(date_str)
        logger.info(f"日期解析成功: {date}")

        news = fetcher.get_news_by_date(date)

        if news:
            logger.info(f"成功获取新闻,包含 {len(news['summary'])} 条要点")
            return news
        else:
            logger.warning(f"未找到 {date} 的新闻")
            return None

    except ValueError as e:
        logger.error(f"日期解析失败: {str(e)}")
        raise
    except Exception as e:
        logger.error(f"网络请求失败: {str(e)}")
        raise
```

### 4. 添加超时控制

```python
import signal
from scripts.fetch_news import XinwenLiuboFetcher
from datetime import datetime

class TimeoutError(Exception):
    pass

def timeout_handler(signum, frame):
    raise TimeoutError("操作超时")

def fetch_with_timeout(date_str, timeout=30):
    # 设置超时
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(timeout)

    try:
        fetcher = XinwenLiuboFetcher()
        date = fetcher.parse_date(date_str)
        news = fetcher.get_news_by_date(date)
        return news
    finally:
        signal.alarm(0)  # 取消超时

try:
    news = fetch_with_timeout("2026-03-09", timeout=10)
except TimeoutError:
    print("请求超时,请检查网络连接")
```

---

## 调试技巧

### 1. 启用详细日志

```python
import logging
from scripts.fetch_news import XinwenLiuboFetcher

# 启用调试日志
logging.basicConfig(level=logging.DEBUG)

fetcher = XinwenLiuboFetcher()
news = fetcher.get_news_by_date(datetime.now())
```

### 2. 检查网络连接

```python
import requests

def check_connection():
    try:
        response = requests.get("http://mrxwlb.com", timeout=5)
        print(f"网络正常,状态码: {response.status_code}")
        return True
    except Exception as e:
        print(f"网络异常: {str(e)}")
        return False

# 使用前检查
if check_connection():
    # 继续获取新闻
    pass
```

### 3. 验证数据完整性

```python
from scripts.fetch_news import XinwenLiuboFetcher

fetcher = XinwenLiuboFetcher()
news = fetcher.get_news_by_date(datetime.now())

# 验证数据
if news:
    checks = {
        '日期': bool(news.get('date')),
        '标题': bool(news.get('title')),
        '核心要点': len(news.get('summary', [])) > 0,
        '完整内容': len(news.get('full_content', '')) > 0,
        'URL': bool(news.get('url'))
    }

    print("数据完整性检查:")
    for field, passed in checks.items():
        status = "✅" if passed else "❌"
        print(f"{status} {field}")
```

---

## 常见问题排查

### 问题1: 脚本运行缓慢

**可能原因:**
- 网络延迟
- 网站响应慢
- 重复请求未使用缓存

**解决方案:**
```python
# 启用缓存
fetcher = XinwenLiuboFetcher(cache_enabled=True)

# 批量查询代替多次单独查询
news_list = fetcher.get_news_by_range(start_date, end_date)
```

### 问题2: 返回内容不完整

**可能原因:**
- HTML结构变化
- 页面加载不完整

**解决方案:**
```python
# 检查实际内容
news = fetcher.get_news_by_date(datetime.now())
if news:
    print(f"核心要点数量: {len(news['summary'])}")
    print(f"完整内容长度: {len(news['full_content'])}")

    # 如果核心要点为空,尝试从完整内容提取
    if not news['summary']:
        print("警告: 核心要点为空,完整内容可能可用")
```

### 问题3: 频繁请求被限制

**解决方案:**
```python
import time

# 添加请求间隔
def fetch_multiple_dates(dates):
    fetcher = XinwenLiuboFetcher()
    results = []

    for date in dates:
        news = fetcher.get_news_by_date(date)
        results.append(news)
        time.sleep(2)  # 每次请求间隔2秒

    return results
```

---

## 获取帮助

如果遇到未在此文档中描述的错误:

1. 查看脚本日志输出
2. 访问 [mrxwlb.com](http://mrxwlb.com) 确认网站是否正常
3. 检查网络连接
4. 查看 [API参考文档](API.md) 了解更多细节
