#!/bin/bash
# 构建脚本 - 从开发目录更新发布目录

set -e

echo "=================================="
echo "构建 OpenClaw Skill 发布包"
echo "=================================="
echo ""

# 确认操作
read -p "这将更新 dist/ 目录，是否继续？(y/N) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "已取消"
    exit 1
fi

# 清空旧的发布文件
echo "正在清理旧的发布文件..."
rm -rf dist/xwlb
mkdir -p dist/xwlb

# 复制核心文件
echo "正在复制核心文件..."
cp skills/xwlb/scripts/fetch_news.py dist/xwlb/scripts/
cp skills/xwlb/scripts/requirements.txt dist/xwlb/scripts/
chmod +x dist/xwlb/scripts/fetch_news.py

# 复制参考文档
echo "正在复制参考文档..."
mkdir -p dist/xwlb/references
cp skills/xwlb/USAGE.md dist/xwlb/references/
cp skills/xwlb/references/API.md dist/xwlb/references/
cp skills/xwlb/references/ERROR_HANDLING.md dist/xwlb/references/

# 创建精简的 SKILL.md
echo "正在创建 SKILL.md..."
cat > dist/xwlb/SKILL.md << 'EOF'
---
name: xwlb
description: "查询《新闻联播》文字版内容。使用场景: (1) 查询特定日期的新闻联播内容 (2) 查询时间段的新闻联播汇总 (3) 获取新闻联播的核心内容摘要 (4) 获取新闻联播完整文字版。不适用于: 实时新闻、其他新闻源、视频内容。"
metadata:
  openclaw:
    emoji: "📺"
    requires:
      bins: ["python3"]
    install:
      - id: pip
        kind: pip
        package: requests>=2.31.0
      - id: pip
        kind: pip
        package: beautifulsoup4>=4.12.0
---

# 新闻联播查询

查询《新闻联播》文字版内容，支持单日查询、时间段查询和多种输出格式。

## 快速开始

### 查询今天的新闻

```bash
python3 scripts/fetch_news.py --date today
```

### 查询特定日期

```bash
python3 scripts/fetch_news.py --date 2026-03-09
python3 scripts/fetch_news.py --date 20260309
python3 scripts/fetch_news.py --date yesterday
```

### 查询时间段

```bash
# 查询最近7天
python3 scripts/fetch_news.py --days 7

# 查询日期范围
python3 scripts/fetch_news.py --start 2026-03-01 --end 2026-03-09
```

### 选择输出格式

```bash
# 核心要点（默认）
python3 scripts/fetch_news.py --date 2026-03-09

# 完整内容
python3 scripts/fetch_news.py --date 2026-03-09 --format full

# JSON格式
python3 scripts/fetch_news.py --date 2026-03-09 --format json
```

## 核心功能

- **单日查询**: 查询特定日期的新闻联播内容
- **时间段查询**: 查询最近N天或指定日期范围
- **多种格式**: 核心要点、完整内容、JSON格式
- **智能缓存**: 减少重复请求，提高性能

## 何时使用

✅ **使用此 Skill 当:**
- 需要了解特定日期的重要新闻
- 研究某段时间的新闻趋势
- 获取官方新闻稿的准确内容
- 新闻研究和分析工作

❌ **不使用此 Skill 当:**
- 需要实时新闻更新（新闻联播每日更新一次）
- 需要视频内容
- 需要其他新闻源的内容

## 数据来源

所有新闻联播内容来自 [每日新闻联播](http://mrxwlb.com) 网站。

## 安装依赖

首次使用前，请安装 Python 依赖：

```bash
pip3 install requests beautifulsoup4
```

## 详细文档

- [完整使用指南](references/USAGE.md)
- [Python API文档](references/API.md)
- [错误处理指南](references/ERROR_HANDLING.md)
EOF

# 测试发布版本
echo ""
echo "正在测试发布版本..."
cd dist/xwlb
if python3 scripts/fetch_news.py --date 2026-03-09 --format summary > /dev/null 2>&1; then
    echo "✅ 测试通过"
else
    echo "❌ 测试失败"
    exit 1
fi
cd ../..

echo ""
echo "=================================="
echo "✅ 构建完成！"
echo "=================================="
echo ""
echo "发布包位置: dist/"
echo "安装方式:"
echo "  1. cd dist && ./install.sh"
echo "  2. cp -r dist/xwlb /path/to/openclaw/skills/"
echo ""
echo "文件清单:"
ls -lh dist/xwlb/
echo ""
echo "总大小:"
du -sh dist/
echo ""
