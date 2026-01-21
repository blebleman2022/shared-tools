# 图片文字提取工具使用指南

## 概述

`extract_image_text.py` 是一个强大的图片文字提取工具，能够将图片中的文字内容自动转换为Markdown格式，特别擅长识别和转换表格数据。

## 特性

- ✅ 自动识别图片中的文字
- ✅ 智能检测表格并转换为Markdown表格
- ✅ 支持多种输出格式（Markdown、纯文本、JSON）
- ✅ 可作为独立脚本或模块使用
- ✅ 基于SiliconFlow VLM，准确率高

## 安装依赖

确保已安装必要的依赖：

```bash
pip install -r requirements.txt
```

## 使用方法

### 方法1：命令行使用

#### 基本用法

```bash
# 提取图片文字（默认Markdown格式）
python3 extract_image_text.py "https://example.com/image.jpg"

# 指定输出格式
python3 extract_image_text.py "https://example.com/image.jpg" --format plain
python3 extract_image_text.py "https://example.com/image.jpg" --format json

# 显示详细信息
python3 extract_image_text.py "https://example.com/image.jpg" --verbose

# 包含原始分析数据
python3 extract_image_text.py "https://example.com/image.jpg" --raw
```

#### 命令行参数

| 参数 | 简写 | 类型 | 说明 | 默认值 |
|------|------|------|------|--------|
| `image_url` | - | string | **必需** - 要解析的图片URL | - |
| `--format` | `-f` | choice | 输出格式：`markdown`, `plain`, `json` | `markdown` |
| `--verbose` | `-v` | flag | 显示详细信息 | False |
| `--raw` | `-r` | flag | 包含原始分析结果 | False |

### 方法2：Python模块导入

#### 基本示例

```python
import asyncio
from extract_image_text import extract_image_text

async def main():
    # 示例1：提取表格图片
    image_url = "https://example.com/table.jpg"
    result = await extract_image_text(image_url)

    if result["success"]:
        print("Markdown表格:")
        print(result["content"])
    else:
        print(f"提取失败: {result['error']}")

# 运行
asyncio.run(main())
```

#### 高级示例

```python
import asyncio
import json
from extract_image_text import extract_image_text

async def advanced_example():
    # 指定输出格式
    result = await extract_image_text(
        image_url="https://example.com/table.jpg",
        output_format="json",
        include_raw=True
    )

    if result["success"]:
        # 访问提取的数据
        print(f"是否为表格: {result['is_chart']}")
        print(f"置信度: {result['confidence']}")
        print(f"表格内容:\n{result['content']}")

        # 如果是JSON格式，访问完整数据
        if result["output_format"] == "json":
            print(f"\n完整数据:\n{json.dumps(result, ensure_ascii=False, indent=2)}")
    else:
        print(f"错误: {result['error']}")

# 运行
asyncio.run(advanced_example())
```

## 输出格式说明

### 1. Markdown格式（默认）

当检测到表格时，输出Markdown表格：

```markdown
| 列1 | 列2 | 列3 |
|-----|-----|-----|
| 值1 | 值2 | 值3 |
```

当检测到普通文本时，输出描述性文字。

### 2. 纯文本格式

输出图片内容的纯文本描述：

```
这是一张表格，包含以下内容：
- 列1：标题
- 列2：标题
- 列3：标题
```

### 3. JSON格式

输出完整的结构化数据：

```json
{
  "success": true,
  "image_url": "https://example.com/image.jpg",
  "is_chart": true,
  "chart_type": "table",
  "confidence": 0.98,
  "content": "| 列1 | 列2 | 列3 |\n|-----|-----|-----|\n| 值1 | 值2 | 值3 |",
  "content_type": "table",
  "markdown_table": "| 列1 | 列2 | 列3 |\n|-----|-----|-----|\n| 值1 | 值2 | 值3 |",
  "data_points": [...]
}
```

## 实际应用场景

### 场景1：从文章中提取表格

```python
import asyncio
from extract_image_text import extract_image_text

async def extract_table_from_article():
    # 文章中的表格图片URL
    table_url = "https://mmbiz.qpic.cn/.../table.png"

    result = await extract_image_text(
        image_url=table_url,
        output_format="markdown"
    )

    if result["success"] and result["is_chart"]:
        print("提取的表格:")
        print(result["content"])
        # 可以直接粘贴到Markdown文档中
    else:
        print("未检测到表格或提取失败")

asyncio.run(extract_table_from_article())
```

### 场景2：批量处理多张图片

```python
import asyncio
from extract_image_text import extract_image_text

async def batch_extract(image_urls):
    results = []
    for url in image_urls:
        result = await extract_image_text(url)
        results.append(result)
    return results

async def main():
    urls = [
        "https://example.com/image1.jpg",
        "https://example.com/image2.jpg",
        "https://example.com/image3.jpg"
    ]

    results = await batch_extract(urls)

    for i, result in enumerate(results):
        print(f"\n=== 图片 {i+1} ===")
        if result["success"]:
            print(f"类型: {result['chart_type']}")
            print(f"内容: {result['content'][:100]}...")
        else:
            print(f"失败: {result['error']}")

asyncio.run(main())
```

### 场景3：集成到其他脚本中

```python
# integrate_results.py 中的一部分
async def process_image_element(image_url):
    """处理图片元素"""
    result = await extract_image_text(
        image_url=image_url,
        output_format="markdown",
        include_raw=False
    )

    if result["success"]:
        if result["is_chart"] and result["chart_type"] == "table":
            # 返回表格内容
            return {
                "type": "table",
                "content": result["content"],
                "confidence": result["confidence"]
            }
        else:
            # 返回图片引用
            return {
                "type": "image",
                "url": image_url
            }
    else:
        # 提取失败，返回图片引用
        return {
            "type": "image",
            "url": image_url
        }
```

## 常见问题

### Q1: 如何提高表格识别准确率？

A1: 确保图片清晰，表格边界明确，避免倾斜或模糊的图片。

### Q2: 支持哪些图片格式？

A2: 支持所有常见的图片格式（PNG、JPG、JPEG、GIF、SVG等），只要可以通过URL访问。

### Q3: 如何处理提取失败的图片？

A3: 检查网络连接、图片URL是否有效、图片是否可公开访问。

### Q4: 可以批量处理吗？

A4: 可以，但建议控制并发数量，避免API限流。

## 性能说明

- 单张图片分析时间：约5-10秒（取决于图片复杂度）
- 支持并发处理，但建议限制并发数量
- API调用有频率限制，请合理使用

## 示例输出

### 示例1：表格图片

```bash
$ python3 extract_image_text.py "https://example.com/table.jpg"
```

输出：
```
✅ 提取成功!
📷 图片URL: https://example.com/table.jpg
📊 类型: table
🎯 置信度: 0.98
📝 内容类型: table

📄 内容:
| 列1 | 列2 | 列3 |
|-----|-----|-----|
| 值1 | 值2 | 值3 |
```

### 示例2：文本图片

```bash
$ python3 extract_image_text.py "https://example.com/text.jpg"
```

输出：
```
✅ 提取成功!
📷 图片URL: https://example.com/text.jpg
📊 类型: text
🎯 置信度: 0.95
📝 内容类型: text

📄 内容:
这是一张包含文字的图片，内容如下：
第一行文字
第二行文字
第三行文字
```

## 注意事项

1. **API限制**: 请遵守SiliconFlow API的使用限制
2. **图片大小**: 建议图片大小不超过5MB
3. **清晰度**: 图片越清晰，识别准确率越高
4. **隐私**: 请确保有权限处理目标图片
