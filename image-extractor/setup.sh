#!/bin/bash

# 图片文字提取工具集 - 环境设置脚本

echo "=========================================="
echo "📷➡️📝 图片文字提取工具集 - 环境设置"
echo "=========================================="
echo ""

# 检查Python版本
python_version=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
required_version="3.9"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" = "$required_version" ]; then
    echo "✅ Python版本检查通过: $python_version"
else
    echo "❌ Python版本需要 >= $required_version，当前版本: $python_version"
    exit 1
fi

# 检查是否在正确的目录
if [ ! -f "extract_image_text.py" ]; then
    echo "❌ 错误: 请在 shared-tools/image-extractor 目录中运行此脚本"
    exit 1
fi

# 检查.env文件
echo ""
echo "检查环境配置..."

# 尝试找到.env文件
env_file=""
if [ -f "../backend/.env" ]; then
    env_file="../backend/.env"
elif [ -f ".env" ]; then
    env_file=".env"
elif [ -f "/Users/blebleman/sync/文章改写/content-rewrite/backend/.env" ]; then
    env_file="/Users/blebleman/sync/文章改写/content-rewrite/backend/.env"
else
    echo "⚠️  警告: 未找到.env文件"
    echo "请确保在以下位置之一创建.env文件:"
    echo "  - ../backend/.env"
    echo "  - ./.env"
    echo "  - ~/sync/文章改写/content-rewrite/backend/.env"
    echo ""
    echo ".env文件应包含:"
    echo "  SILICONFLOW_API_KEY=your_api_key_here"
    echo ""
    read -p "按Enter键继续（如果已创建.env文件）..."
fi

if [ -n "$env_file" ]; then
    echo "✅ 找到.env文件: $env_file"
fi

# 检查依赖
echo ""
echo "检查依赖包..."

# 切换到backend目录安装依赖
backend_dir="../backend"
if [ -d "$backend_dir" ]; then
    echo "📦 安装依赖包..."
    cd "$backend_dir"
    pip install -q -r requirements.txt
    cd - > /dev/null
    echo "✅ 依赖包安装完成"
else
    echo "⚠️  警告: 未找到backend目录，请手动安装依赖"
    echo "  cd ../backend && pip install -r requirements.txt"
fi

# 运行测试
echo ""
echo "=========================================="
echo "✅ 环境设置完成!"
echo "=========================================="
echo ""
echo "快速开始:"
echo "  1. 测试基本功能:"
echo "     python3 test_extract_image.py"
echo ""
echo "  2. 提取单张图片:"
echo "     python3 extract_image_text.py \"图片URL\""
echo ""
echo "  3. 查看更多示例:"
echo "     python3 examples.py"
echo ""
echo "  4. 查看文档:"
echo "     cat README.md"
echo ""
