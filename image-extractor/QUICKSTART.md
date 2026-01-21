# 快速开始指南 🚀

本指南将帮助您在5分钟内开始使用图片文字提取工具。

## 📋 前置要求

- Python 3.9+
- SiliconFlow API Key
- 网络连接

## ⚡ 快速设置

### 步骤1：运行自动设置脚本

```bash
cd /Users/blebleman/sync/文章改写/content-rewrite/tools/image-extractor
bash setup.sh
```

### 步骤2：配置API密钥

在项目根目录创建 `.env` 文件：

```bash
# backend/.env
SILICONFLOW_API_KEY=your_api_key_here
```

## ✅ 验证安装

运行测试脚本：

```bash
python3 test_extract_image.py
```

如果看到类似输出，说明安装成功：

```
========================================
测试1: Markdown格式输出
========================================
✅ 提取成功!
类型: table
置信度: 0.98

Markdown内容:
| 列1 | 列2 | 列3 |
```

## 🎯 第一次使用

### 提取单张图片

```bash
python3 extract_image_text.py "图片URL"
```

**示例：**

```bash
python3 extract_image_text.py "https://example.com/table.jpg"
```

输出：
```
✅ 提取成功!
📷 图片URL: https://example.com/table.jpg
📊 类型: table
🎯 置信度: 0.98
📝 内容类型: table

📄 内容:
| 专业组 | 25年选科要求 | 2025年计划数 |
|--------|-------------|-------------|
| 复旦大学(01) | 不限 | 180 |
```

### 指定输出格式

```bash
# 纯文本格式
python3 extract_image_text.py "图片URL" --format plain

# JSON格式
python3 extract_image_text.py "图片URL" --format json

# 显示详细信息
python3 extract_image_text.py "图片URL" --verbose
```

## 📝 作为Python模块使用

创建 `my_script.py`：

```python
import asyncio
from extract_image_text import extract_image_text

async def main():
    # 提取图片
    result = await extract_image_text("图片URL")

    if result["success"]:
        print("内容:")
        print(result["content"])
    else:
        print(f"错误: {result['error']}")

asyncio.run(main())
```

运行：

```bash
python3 my_script.py
```

## 🔍 批量分析图片

### 步骤1：解析文章

首先需要解析文章，生成 `data/parsed_article.json`：

```bash
# 从项目根目录
cd /Users/blebleman/sync/文章改写/content-rewrite
python3 integrate_results.py "https://mp.weixin.qq.com/s/..."
```

### 步骤2：批量分析

```bash
cd /Users/blebleman/sync/文章改写/content-rewrite/tools/image-extractor
python3 analyze_images.py
```

输出：
```
📊 发现 10 张图片，开始分析...
==================================================
✅ 分析完成!
图表数量: 4
总图片数: 10

📈 图表 1:
  位置: 5
  类型: table
  标题: 复旦大学2025年各专业组录取分数线
  置信度: 0.98

分析结果已保存到: data/image_analysis.json
```

## 📚 更多资源

- 📖 [完整文档](README.md)
- 📘 [详细使用指南](docs/EXTRACT_IMAGE_USAGE.md)
- 💡 [示例代码](examples.py)
- 🧪 [测试脚本](test_extract_image.py)

## ❓ 遇到问题？

### 常见错误

**错误：未找到.env文件**
```
解决方案：
1. 确保在 backend/.env 中配置了 SILICONFLOW_API_KEY
2. 或在 tools/image-extractor/.env 中配置
```

**错误：模块导入失败**
```
解决方案：
1. 确保已安装依赖：pip install -r ../backend/requirements.txt
2. 确保在正确的目录中运行脚本
```

**错误：图片URL无法访问**
```
解决方案：
1. 检查图片URL是否正确
2. 确保图片可公开访问
3. 检查网络连接
```

## 🎓 下一步

- 查看 [examples.py](examples.py) 了解高级用法
- 阅读 [完整文档](README.md) 了解更多功能
- 尝试在您的项目中使用这些工具

---

祝您使用愉快！🎉
