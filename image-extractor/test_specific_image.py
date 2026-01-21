#!/usr/bin/env python3
"""
测试特定图片的详细内容
"""

import asyncio
import json
from extract_image_text import extract_image_text


async def test_image_details():
    """详细测试图片内容"""
    image_url = "https://minimax-algeng-chat-tts.oss-cn-wulanchabu.aliyuncs.com/ccv2%2F2026-01-21%2FMiniMax-M2%2F2009671054485627641%2Fc7d76fc5223dff66fd8459214d043f43f6991eccad6d22503d904ac1a23a24b6..png?Expires=1769079421&OSSAccessKeyId=LTAI5tGLnRTkBjLuYPjNcKQ8&Signature=9opwGD9%2BkbsUzDDNC1NC8KrOazo%3D"

    print("=" * 80)
    print("🔍 详细分析图片内容")
    print("=" * 80)

    result = await extract_image_text(
        image_url,
        output_format="json",
        include_raw=True
    )

    if not result["success"]:
        print(f"❌ 提取失败: {result['error']}")
        return

    # 打印基本信息
    print(f"\n✅ 基本信息:")
    print(f"  是否为图表: {result['is_chart']}")
    print(f"  图表类型: {result.get('chart_type', 'N/A')}")
    print(f"  置信度: {result.get('confidence', 0):.2f}")
    print(f"  内容类型: {result.get('content_type', 'N/A')}")

    # 检查markdown_table
    print(f"\n📊 Markdown表格数据:")
    if "markdown_table" in result:
        markdown_table = result["markdown_table"]
        print(f"  长度: {len(markdown_table)} 字符")
        print(f"  内容:\n{markdown_table}")
    else:
        print("  ❌ 没有找到markdown_table字段")

    # 检查title字段
    print(f"\n🏷️ 标题信息:")
    if "title" in result["raw_analysis"]:
        title = result["raw_analysis"]["title"]
        print(f"  标题: {title}")
    else:
        print("  ❌ 没有找到title字段")

    # 检查原始分析结果
    print(f"\n🔍 原始分析结果:")
    raw_analysis = result["raw_analysis"]
    print(f"  description前200字符:")
    desc = raw_analysis.get("description", "")
    print(f"  {desc[:200]}...")

    # 检查data_points
    print(f"\n📋 数据点:")
    if "data_points" in raw_analysis:
        data_points = raw_analysis["data_points"]
        print(f"  数量: {len(data_points)}")
        for i, dp in enumerate(data_points[:5]):  # 只显示前5个
            print(f"  {i+1}. {dp}")
    else:
        print("  ❌ 没有找到data_points字段")

    # 保存完整JSON到文件
    with open("/tmp/image_analysis_debug.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(f"\n💾 完整JSON已保存到: /tmp/image_analysis_debug.json")


if __name__ == "__main__":
    asyncio.run(test_image_details())
