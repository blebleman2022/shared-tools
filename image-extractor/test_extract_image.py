#!/usr/bin/env python3
"""
测试图片文字提取功能
"""

import asyncio
import json
from extract_image_text import extract_image_text


async def test_markdown_format():
    """测试Markdown格式输出"""
    print("=" * 80)
    print("测试1: Markdown格式输出")
    print("=" * 80)

    image_url = "https://mmbiz.qpic.cn/mmbiz_png/ia0OSibUXYs5r8FF1kp2m9z0T0JNibuhsibicrAKSzMlAYZUCZObKrYgX0trtUsLLUTJs9XMwjrfZJ62s44oWfRz9UQ/640?wx_fmt=png&from=appmsg#imgIndex=2"

    result = await extract_image_text(image_url, output_format="markdown")

    if result["success"]:
        print(f"✅ 提取成功!")
        print(f"类型: {result.get('chart_type', 'text')}")
        print(f"置信度: {result.get('confidence', 0):.2f}")
        print(f"\nMarkdown内容:\n{result['content']}")
    else:
        print(f"❌ 提取失败: {result['error']}")


async def test_json_format():
    """测试JSON格式输出"""
    print("\n" + "=" * 80)
    print("测试2: JSON格式输出")
    print("=" * 80)

    image_url = "https://mmbiz.qpic.cn/mmbiz_png/ia0OSibUXYs5r8FF1kp2m9z0T0JNibuhsibicrAKSzMlAYZUCZObKrYgX0trtUsLLUTJs9XMwjrfZJ62s44oWfRz9UQ/640?wx_fmt=png&from=appmsg#imgIndex=2"

    result = await extract_image_text(
        image_url,
        output_format="json",
        include_raw=True
    )

    if result["success"]:
        print(f"✅ 提取成功!")
        print(f"\n完整JSON数据:")
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"❌ 提取失败: {result['error']}")


async def test_plain_format():
    """测试纯文本格式输出"""
    print("\n" + "=" * 80)
    print("测试3: 纯文本格式输出")
    print("=" * 80)

    image_url = "https://mmbiz.qpic.cn/mmbiz_png/ia0OSibUXYs5r8FF1kp2m9z0T0JNibuhsibicrAKSzMlAYZUCZObKrYgX0trtUsLLUTJs9XMwjrfZJ62s44oWfRz9UQ/640?wx_fmt=png&from=appmsg#imgIndex=2"

    result = await extract_image_text(image_url, output_format="plain")

    if result["success"]:
        print(f"✅ 提取成功!")
        print(f"类型: {result.get('chart_type', 'text')}")
        print(f"\n纯文本内容:\n{result['content']}")
    else:
        print(f"❌ 提取失败: {result['error']}")


async def main():
    """运行所有测试"""
    await test_markdown_format()
    await test_plain_format()
    await test_json_format()

    print("\n" + "=" * 80)
    print("✅ 所有测试完成!")
    print("=" * 80)


if __name__ == "__main__":
    asyncio.run(main())
