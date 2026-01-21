#!/usr/bin/env python3
"""
图片文字提取工具使用示例
"""

import asyncio
import json
from extract_image_text import extract_image_text


async def example_1_basic_usage():
    """示例1：基本使用"""
    print("=" * 80)
    print("示例1：基本使用")
    print("=" * 80)

    image_url = "https://example.com/table.jpg"
    result = await extract_image_text(image_url)

    if result["success"]:
        print(f"✅ 提取成功!")
        print(f"类型: {result.get('chart_type', 'text')}")
        print(f"置信度: {result.get('confidence', 0):.2f}")
        print(f"\n内容:\n{result['content']}")
    else:
        print(f"❌ 提取失败: {result['error']}")


async def example_2_json_format():
    """示例2：JSON格式输出"""
    print("\n" + "=" * 80)
    print("示例2：JSON格式输出")
    print("=" * 80)

    image_url = "https://example.com/table.jpg"
    result = await extract_image_text(
        image_url,
        output_format="json",
        include_raw=True
    )

    if result["success"]:
        print("✅ 提取成功!")
        print(f"\n完整JSON数据:")
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"❌ 提取失败: {result['error']}")


async def example_3_batch_processing():
    """示例3：批量处理多张图片"""
    print("\n" + "=" * 80)
    print("示例3：批量处理多张图片")
    print("=" * 80)

    image_urls = [
        "https://example.com/table1.jpg",
        "https://example.com/table2.jpg",
        "https://example.com/text.jpg"
    ]

    results = []
    for url in image_urls:
        result = await extract_image_text(url)
        results.append(result)

    # 打印结果摘要
    for i, result in enumerate(results, 1):
        print(f"\n图片 {i}:")
        if result["success"]:
            print(f"  ✅ 类型: {result.get('chart_type', 'text')}")
            print(f"  置信度: {result.get('confidence', 0):.2f}")
        else:
            print(f"  ❌ 失败: {result['error']}")


async def example_4_integration():
    """示例4：集成到其他系统"""
    print("\n" + "=" * 80)
    print("示例4：集成到其他系统")
    print("=" * 80)

    async def process_image_element(image_url):
        """处理图片元素，返回结构化数据"""
        result = await extract_image_text(
            image_url,
            output_format="json",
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

    # 测试
    image_url = "https://example.com/table.jpg"
    processed = await process_image_element(image_url)
    print(f"处理结果: {json.dumps(processed, ensure_ascii=False, indent=2)}")


async def main():
    """运行所有示例"""
    print("📷➡️📝 图片文字提取工具使用示例\n")

    await example_1_basic_usage()
    await example_2_json_format()
    await example_3_batch_processing()
    await example_4_integration()

    print("\n" + "=" * 80)
    print("✅ 所有示例运行完成!")
    print("=" * 80)


if __name__ == "__main__":
    asyncio.run(main())
