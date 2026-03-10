#!/usr/bin/env python3
"""
调试脚本 - 测试网站连接和数据抓取
"""

import requests
from bs4 import BeautifulSoup

def test_connection():
    """测试网站连接"""
    url = "http://mrxwlb.com/category/mrxwlb-text/"

    print(f"正在访问: {url}")
    print("="*60)

    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Connection': 'keep-alive'
        }
        response = requests.get(url, headers=headers, timeout=10)
        print(f"✅ 连接成功!")
        print(f"状态码: {response.status_code}")
        print(f"内容长度: {len(response.text)} 字符")
        print()

        # 解析HTML
        soup = BeautifulSoup(response.text, 'html.parser')

        # 查找所有文章
        articles = soup.find_all('article')
        print(f"找到 {len(articles)} 个文章元素")
        print()

        # 显示前3个文章的信息
        for i, article in enumerate(articles[:3], 1):
            print(f"文章 {i}:")
            print("-" * 60)

            # 查找标题
            title_elem = article.find('h2')
            if title_elem:
                title = title_elem.get_text(strip=True)
                print(f"标题: {title}")
            else:
                print("标题: 未找到")

            # 查找链接
            link_elem = article.find('a')
            if link_elem:
                href = link_elem.get('href', '')
                print(f"链接: {href}")

            # 查找内容摘要
            content_div = article.find('div', class_='entry-content')
            if content_div:
                items = content_div.find_all('li')
                print(f"核心要点数量: {len(items)}")
                if items:
                    print(f"第一条要点: {items[0].get_text(strip=True)[:80]}...")

            print()

        # 保存HTML到文件供检查
        with open('/tmp/debug_page.html', 'w', encoding='utf-8') as f:
            f.write(response.text)
        print(f"✅ HTML内容已保存到 /tmp/debug_page.html")
        print(f"可以用浏览器打开查看: file:///tmp/debug_page.html")

    except Exception as e:
        print(f"❌ 错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    test_connection()
