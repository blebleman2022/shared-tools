#!/usr/bin/env python3
"""
单个图片文字提取器 - 将图片中的文字解析为Markdown格式

功能：
- 解析图片中的文字内容
- 自动识别表格并转换为Markdown表格
- 输出纯文本或Markdown格式

使用方法：
1. 命令行：
   python3 extract_image_text.py "图片URL"

2. 作为模块导入：
   from extract_image_text import extract_image_text
   result = await extract_image_text("图片URL")
"""

import asyncio
import json
import sys
import argparse
from pathlib import Path

# 加载.env文件
from dotenv import load_dotenv

# 尝试多个可能的.env路径
env_paths = [
    Path('/Users/blebleman/sync/文章改写/content-rewrite/backend/.env'),
    Path(__file__).parent / '.env'
]

env_loaded = False
for env_path in env_paths:
    if env_path.exists():
        load_dotenv(env_path)
        env_loaded = True
        break

if not env_loaded:
    print("⚠️ 警告: 未找到.env文件，请确保API密钥已配置")

# 添加项目路径
backend_path = Path('/Users/blebleman/sync/文章改写/content-rewrite/backend')
sys.path.insert(0, str(backend_path))

from app.services.siliconflow_service import SiliconFlowService
from app.core.config import Settings


async def extract_image_text(
    image_url: str,
    output_format: str = "markdown",
    include_raw: bool = False
) -> dict:
    """
    提取图片中的文字并转换为Markdown格式

    Args:
        image_url: 图片URL
        output_format: 输出格式 ("markdown", "plain", "json")
        include_raw: 是否包含原始分析结果

    Returns:
        dict: 包含提取结果的字典
    """
    try:
        # 初始化服务
        settings = Settings()
        service = SiliconFlowService(settings)

        # 构建请求数据
        images = [{
            "url": image_url,
            "position": 0
        }]

        # 调用VLM分析
        result = await service.extract_images(images)

        if not result.results:
            return {
                "success": False,
                "error": "No analysis results returned",
                "image_url": image_url
            }

        analysis = result.results[0]

        # 提取分析结果
        analysis_dict = analysis.analysis
        is_chart = analysis.is_chart
        chart_type = analysis_dict.get('chart_type')
        confidence = analysis_dict.get('confidence', 0)

        # 构建响应
        response = {
            "success": True,
            "image_url": image_url,
            "is_chart": is_chart,
            "chart_type": chart_type,
            "confidence": confidence,
            "output_format": output_format
        }

        # 处理描述文本
        description = analysis_dict.get('description', '')

        # 如果description是JSON字符串，尝试解析
        if description.strip().startswith('{'):
            try:
                desc_obj = json.loads(description)
                if isinstance(desc_obj, dict) and 'description' in desc_obj:
                    description = desc_obj['description']
            except:
                pass

        # 根据输出格式处理
        if output_format == "markdown":
            # Markdown格式输出
            if is_chart and chart_type == "table":
                # 表格：提取Markdown表格
                markdown_table = analysis_dict.get('markdown_table', '')
                if markdown_table:
                    # 添加表格标题
                    title = analysis_dict.get('title', '')
                    if title:
                        # 在表格上方添加标题
                        response["content"] = f"## {title}\n\n{markdown_table}"
                    else:
                        response["content"] = markdown_table
                    response["content_type"] = "table"
                else:
                    # 没有表格，输出描述
                    response["content"] = description
                    response["content_type"] = "text"
            else:
                # 普通文本
                response["content"] = description
                response["content_type"] = "text" if not is_chart else "chart"

        elif output_format == "plain":
            # 纯文本输出
            response["content"] = description
            response["content_type"] = "text"

        elif output_format == "json":
            # JSON格式输出（完整数据）
            response["raw_analysis"] = analysis_dict
            response["content"] = description
            response["content_type"] = "chart" if is_chart else "text"

            if analysis_dict.get('markdown_table'):
                response["markdown_table"] = analysis_dict['markdown_table']

            if analysis_dict.get('data_points'):
                response["data_points"] = analysis_dict['data_points']

        # 如果需要，包含原始分析结果
        if include_raw:
            response["raw_result"] = {
                "is_chart": analysis.is_chart,
                "chart_data": analysis.chart_data.dict() if analysis.chart_data else None
            }

        return response

    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "image_url": image_url
        }


def print_result(result: dict, verbose: bool = False):
    """打印提取结果"""
    if not result["success"]:
        print(f"❌ 提取失败: {result.get('error', 'Unknown error')}")
        return

    # 打印基本信息
    print(f"✅ 提取成功!")
    print(f"📷 图片URL: {result['image_url']}")
    print(f"📊 类型: {result.get('chart_type', 'text')}")
    print(f"🎯 置信度: {result.get('confidence', 0):.2f}")
    print(f"📝 内容类型: {result.get('content_type', 'unknown')}")
    print()

    # 打印内容
    if "content" in result:
        print("📄 内容:")
        print("-" * 80)
        print(result["content"])
        print("-" * 80)
        print()

    # 如果是表格，显示额外信息
    if result.get("content_type") == "table":
        print(f"✅ 检测到表格 (置信度: {result.get('confidence', 0):.2f})")

    # 如果是JSON格式且需要详细信息
    if verbose and result["output_format"] == "json":
        print("\n🔍 详细信息:")
        print(json.dumps(result, ensure_ascii=False, indent=2))


async def main():
    """命令行入口"""
    parser = argparse.ArgumentParser(
        description="提取图片中的文字并转换为Markdown格式",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  %(prog)s "https://example.com/image.jpg"                    # 提取并输出Markdown
  %(prog)s "https://example.com/image.jpg" --format plain    # 输出纯文本
  %(prog)s "https://example.com/image.jpg" --format json     # 输出完整JSON
  %(prog)s "https://example.com/image.jpg" --verbose       # 显示详细信息
        """
    )

    parser.add_argument(
        "image_url",
        help="要解析的图片URL"
    )

    parser.add_argument(
        "-f", "--format",
        choices=["markdown", "plain", "json"],
        default="markdown",
        help="输出格式 (默认: markdown)"
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="显示详细信息"
    )

    parser.add_argument(
        "-r", "--raw",
        action="store_true",
        help="包含原始分析结果"
    )

    args = parser.parse_args()

    # 提取图片文字
    print(f"🔍 正在分析图片: {args.image_url}")
    print("=" * 80)

    result = await extract_image_text(
        image_url=args.image_url,
        output_format=args.format,
        include_raw=args.raw
    )

    # 打印结果
    print_result(result, verbose=args.verbose)


# 示例用法
async def example_usage():
    """示例：如何作为模块使用"""
    # 示例1：基本使用
    image_url = "https://example.com/table_image.jpg"
    result = await extract_image_text(image_url)

    if result["success"]:
        print("Markdown内容:")
        print(result["content"])

    # 示例2：获取JSON格式
    result_json = await extract_image_text(
        image_url,
        output_format="json",
        include_raw=True
    )

    print("\n完整数据:")
    print(json.dumps(result_json, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
