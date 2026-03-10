#!/bin/bash
# 新闻联播查询 Skill 安装脚本

set -e

echo "================================"
echo "新闻联播查询 Skill 安装向导"
echo "================================"
echo ""

# 检查 Python
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: 未找到 Python 3"
    echo "请先安装 Python 3.6 或更高版本"
    exit 1
fi

echo "✅ Python 3 已安装: $(python3 --version)"
echo ""

# 检查 pip3
if ! command -v pip3 &> /dev/null; then
    echo "❌ 错误: 未找到 pip3"
    echo "请先安装 pip3"
    exit 1
fi

echo "✅ pip3 已安装"
echo ""

# 询问安装路径
echo "请选择 OpenClaw Skills 目录:"
echo "1. /usr/local/lib/openclaw/skills"
echo "2. ~/.openclaw/skills"
echo "3. 自定义路径"
echo ""
read -p "请输入选择 (1/2/3) [默认: 2]: " choice

case $choice in
    1)
        SKILLS_DIR="/usr/local/lib/openclaw/skills"
        ;;
    2|"")
        SKILLS_DIR="$HOME/.openclaw/skills"
        ;;
    3)
        read -p "请输入自定义路径: " SKILLS_DIR
        ;;
    *)
        echo "❌ 无效选择"
        exit 1
        ;;
esac

echo ""
echo "安装路径: $SKILLS_DIR"
echo ""

# 创建目标目录
mkdir -p "$SKILLS_DIR"

# 复制 Skill
echo "正在安装 xwlb Skill..."
cp -r xwlb "$SKILLS_DIR/"

echo "✅ Skill 已复制到: $SKILLS_DIR/xwlb"
echo ""

# 安装 Python 依赖
echo "正在安装 Python 依赖..."
cd "$SKILLS_DIR/xwlb"

if [ -f "scripts/requirements.txt" ]; then
    pip3 install -q -r scripts/requirements.txt
    echo "✅ Python 依赖已安装"
else
    echo "⚠️  未找到 requirements.txt，跳过依赖安装"
fi

echo ""
echo "================================"
echo "✅ 安装完成！"
echo "================================"
echo ""
echo "快速开始:"
echo ""
echo "  cd $SKILLS_DIR/xwlb"
echo "  python3 scripts/fetch_news.py --date today"
echo ""
echo "文档位置:"
echo "  - 快速开始: $SKILLS_DIR/xwlb/SKILL.md"
echo "  - 使用指南: $SKILLS_DIR/xwlb/references/USAGE.md"
echo "  - API文档: $SKILLS_DIR/xwlb/references/API.md"
echo ""
