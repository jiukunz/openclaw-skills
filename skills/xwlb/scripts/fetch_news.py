#!/usr/bin/env python3
"""
新闻联播内容查询脚本
从 mrxwlb.com 抓取新闻联播文字版内容
"""

import sys
import json
import argparse
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import re
import time

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    print("错误: 缺少必要的依赖包")
    print("请安装: pip install requests beautifulsoup4")
    sys.exit(1)


class XinwenLiuboFetcher:
    """新闻联播内容抓取器"""

    BASE_URL = "http://mrxwlb.com"
    CATEGORY_URL = f"{BASE_URL}/category/mrxwlb-text/"

    def __init__(self, cache_enabled: bool = True):
        self.cache = {} if cache_enabled else None
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        })

    def parse_date(self, date_str: str) -> datetime:
        """解析日期字符串"""
        date_str = date_str.strip().lower()

        # 处理特殊日期
        if date_str == "today":
            return datetime.now()
        elif date_str == "yesterday":
            return datetime.now() - timedelta(days=1)
        elif date_str == "last week":
            return datetime.now() - timedelta(weeks=1)

        # 处理标准日期格式
        formats = ["%Y-%m-%d", "%Y%m%d"]
        for fmt in formats:
            try:
                return datetime.strptime(date_str, fmt)
            except ValueError:
                continue

        raise ValueError(f"无法解析日期: {date_str}")

    def fetch_news_list(self) -> List[Dict]:
        """获取新闻列表"""
        try:
            response = self.session.get(self.CATEGORY_URL, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')

            articles = []
            for article in soup.find_all('article'):
                title_elem = article.find('h1')
                if not title_elem:
                    continue

                title = title_elem.get_text(strip=True)
                # 提取日期: 2026年03月09日新闻联播文字版
                date_match = re.search(r'(\d{4})年(\d{2})月(\d{2})日', title)
                if date_match:
                    year, month, day = date_match.groups()
                    date_obj = datetime(int(year), int(month), int(day))

                    link_elem = article.find('a')
                    url = link_elem['href'] if link_elem else None

                    # 提取核心要点(在文章摘要中)
                    summary_items = []
                    summary_div = article.find('div', class_='entry-content')
                    if summary_div:
                        items = summary_div.find_all('li')
                        summary_items = [item.get_text(strip=True) for item in items]

                    articles.append({
                        'date': date_obj,
                        'title': title,
                        'url': url,
                        'summary': summary_items
                    })

            return articles
        except Exception as e:
            raise Exception(f"获取新闻列表失败: {str(e)}")

    def fetch_full_content(self, url: str) -> str:
        """获取新闻完整内容"""
        if not url:
            return ""

        try:
            if url.startswith('/'):
                url = self.BASE_URL + url

            # 检查缓存
            if self.cache and url in self.cache:
                return self.cache[url]

            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')

            # 查找正文内容
            content_div = soup.find('div', class_='entry-content')
            if content_div:
                full_text = content_div.get_text(separator='\n', strip=True)
                # 缓存结果
                if self.cache is not None:
                    self.cache[url] = full_text
                return full_text

            return ""
        except Exception as e:
            raise Exception(f"获取完整内容失败: {str(e)}")

    def get_news_by_date(self, date: datetime) -> Optional[Dict]:
        """获取指定日期的新闻"""
        articles = self.fetch_news_list()

        # 查找匹配日期的文章
        for article in articles:
            if article['date'].date() == date.date():
                # 获取完整内容
                full_content = self.fetch_full_content(article['url'])

                return {
                    'date': date.strftime('%Y-%m-%d'),
                    'title': article['title'],
                    'summary': article['summary'],
                    'full_content': full_content,
                    'url': article['url']
                }

        return None

    def get_news_by_range(self, start_date: datetime, end_date: datetime) -> List[Dict]:
        """获取日期范围内的新闻"""
        articles = self.fetch_news_list()

        results = []
        for article in articles:
            if start_date.date() <= article['date'].date() <= end_date.date():
                full_content = self.fetch_full_content(article['url'])

                results.append({
                    'date': article['date'].strftime('%Y-%m-%d'),
                    'title': article['title'],
                    'summary': article['summary'],
                    'full_content': full_content,
                    'url': article['url']
                })

        return sorted(results, key=lambda x: x['date'], reverse=True)

    def format_output(self, news_data: Dict, output_format: str = 'summary') -> str:
        """格式化输出"""
        if not news_data:
            return "未找到新闻内容"

        if output_format == 'json':
            return json.dumps(news_data, ensure_ascii=False, indent=2)

        elif output_format == 'full':
            lines = [
                f"日期: {news_data['date']}",
                f"标题: {news_data['title']}",
                f"\n{'='*60}",
                "\n完整内容:",
                "-" * 60,
                news_data.get('full_content', '完整内容暂不可用'),
                "-" * 60
            ]
            return '\n'.join(lines)

        else:  # summary
            lines = [
                f"📺 {news_data['date']} 新闻联播",
                f"\n【核心要点】"
            ]

            if news_data.get('summary'):
                for i, item in enumerate(news_data['summary'], 1):
                    lines.append(f"{i}. {item}")
            else:
                # 从完整内容中提取要点
                full_content = news_data.get('full_content', '')
                if full_content:
                    # 简单的分段处理
                    paragraphs = full_content.split('\n\n')
                    for para in paragraphs[:5]:  # 只显示前5段
                        if para.strip():
                            lines.append(f"• {para.strip()[:100]}...")

            lines.append(f"\n完整内容: {news_data.get('url', 'N/A')}")
            return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description='查询新闻联播内容')
    parser.add_argument('--date', type=str, help='查询日期 (格式: 2026-03-09 或 20260309 或 today)')
    parser.add_argument('--days', type=int, help='查询最近N天的新闻')
    parser.add_argument('--start', type=str, help='开始日期')
    parser.add_argument('--end', type=str, help='结束日期')
    parser.add_argument('--format', type=str, choices=['summary', 'full', 'json'],
                       default='summary', help='输出格式')
    parser.add_argument('--no-cache', action='store_true', help='禁用缓存')

    args = parser.parse_args()

    fetcher = XinwenLiuboFetcher(cache_enabled=not args.no_cache)

    try:
        # 单日查询
        if args.date:
            date = fetcher.parse_date(args.date)
            news = fetcher.get_news_by_date(date)

            if news:
                print(fetcher.format_output(news, args.format))
            else:
                print(f"未找到 {date.strftime('%Y-%m-%d')} 的新闻联播内容")
                print("提示: 可以尝试查询前后日期的内容")

        # 时间段查询
        elif args.days:
            end_date = datetime.now()
            start_date = end_date - timedelta(days=args.days)

            news_list = fetcher.get_news_by_range(start_date, end_date)

            if news_list:
                print(f"\n📺 最近 {args.days} 天的新闻联播汇总\n")
                print("=" * 60)

                for news in news_list:
                    print(f"\n{news['date']}")
                    print("-" * 60)
                    if news.get('summary'):
                        for item in news['summary'][:3]:  # 只显示前3条
                            print(f"  • {item}")
                    print()

        elif args.start and args.end:
            start_date = fetcher.parse_date(args.start)
            end_date = fetcher.parse_date(args.end)

            news_list = fetcher.get_news_by_range(start_date, end_date)

            if news_list:
                print(f"\n📺 {start_date.strftime('%Y-%m-%d')} 至 {end_date.strftime('%Y-%m-%d')} 的新闻联播\n")
                print("=" * 60)

                for news in news_list:
                    print(f"\n{news['date']}")
                    print("-" * 60)
                    if news.get('summary'):
                        for item in news['summary']:
                            print(f"  • {item}")
                    print()

        else:
            # 默认查询今天
            date = datetime.now()
            news = fetcher.get_news_by_date(date)

            if news:
                print(fetcher.format_output(news, args.format))
            else:
                print(f"未找到今天 ({date.strftime('%Y-%m-%d')}) 的新闻联播内容")
                print("提示: 今日新闻可能尚未更新")

    except Exception as e:
        print(f"错误: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
