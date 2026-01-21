#!/usr/bin/env python3
"""
基本使用示例
"""

from playwright_scraper_ordered import scrape_wechat_article_ordered
import json

def main():
    # 要抓取的 URL
    url = "https://mp.weixin.qq.com/s/737HuRVg6ExtgWa_fWfmGw"

    print(f"🚀 开始抓取: {url}")
    print("=" * 80)

    # 执行抓取
    result = scrape_wechat_article_ordered(url)

    if result:
        print("\n✅ 抓取成功!")
        print(f"标题: {result['title']}")
        print(f"段落数: {sum(1 for el in result['content'] if el['type'] == 'paragraph')}")
        print(f"图片数: {sum(1 for el in result['content'] if el['type'] == 'image')}")

        # 保存结果
        output_file = "output.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

        print(f"\n💾 结果已保存到: {output_file}")

        # 显示前5个元素
        print("\n📝 内容预览:")
        for i, el in enumerate(result["content"][:5], 1):
            if el['type'] == 'paragraph':
                text = el['content'][0]['c']
                print(f"{i}. [段落] {text[:80]}...")
            else:
                print(f"{i}. [图片] {el['content']['url'][:80]}...")
    else:
        print("❌ 抓取失败")

if __name__ == "__main__":
    main()
