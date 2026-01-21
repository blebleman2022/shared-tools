#!/bin/bash

echo "🚀 Playwright Scraper 工具包安装脚本"
echo "=================================="

# 检查 Python
if ! command -v python3 &> /dev/null; then
    echo "❌ 未找到 Python3，请先安装 Python 3.9+"
    exit 1
fi

echo "✅ 找到 Python: $(python3 --version)"

# 安装依赖
echo ""
echo "📦 安装 Python 依赖..."
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ 依赖安装失败"
    exit 1
fi

# 安装 Playwright 浏览器
echo ""
echo "🌐 安装 Playwright 浏览器..."
playwright install chromium

if [ $? -ne 0 ]; then
    echo "❌ Playwright 安装失败"
    exit 1
fi

echo ""
echo "✅ 安装完成！"
echo ""
echo "🎯 快速开始："
echo "   python3 examples/basic_usage.py"
echo ""
echo "📚 查看文档："
echo "   cat README.md"
