#!/usr/bin/env python3
"""
批量抓取示例
"""

from playwright_scraper_ordered import scrape_wechat_article_ordered
import json
import time
import os
from datetime import datetime

def scrape_batch(urls, output_dir="batch_output"):
    """
    批量抓取多个 URL

    Args:
        urls: URL 列表
        output_dir: 输出目录
    """
    # 创建输出目录
    os.makedirs(output_dir, exist_ok=True)

    results = []
    success_count = 0
    fail_count = 0

    print(f"📦 开始批量抓取 {len(urls)} 个 URL")
    print("=" * 80)

    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}] 正在抓取: {url}")

        try:
            result = scrape_wechat_article_ordered(url)

            if result:
                # 保存单个结果
                filename = f"{output_dir}/article_{i:03d}.json"
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(result, f, ensure_ascii=False, indent=2)

                results.append({
                    "url": url,
                    "title": result.get("title", ""),
                    "filename": filename,
                    "status": "success",
                    "elements": len(result.get("content", []))
                })

                print(f"  ✅ 成功: {result.get('title', 'N/A')}")
                print(f"     文件: {filename}")
                success_count += 1
            else:
                print(f"  ❌ 失败: 返回空结果")
                results.append({
                    "url": url,
                    "status": "failed",
                    "error": "Empty result"
                })
                fail_count += 1

        except Exception as e:
            print(f"  ❌ 失败: {str(e)}")
            results.append({
                "url": url,
                "status": "failed",
                "error": str(e)
            })
            fail_count += 1

        # 添加延迟避免被限流
        if i < len(urls):
            print(f"  ⏱️  等待 3 秒...")
            time.sleep(3)

    # 生成汇总报告
    summary = {
        "timestamp": datetime.now().isoformat(),
        "total": len(urls),
        "success": success_count,
        "failed": fail_count,
        "results": results
    }

    summary_file = f"{output_dir}/summary.json"
    with open(summary_file, 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print("\n" + "=" * 80)
    print("📊 抓取完成!")
    print(f"总计: {len(urls)}")
    print(f"成功: {success_count}")
    print(f"失败: {fail_count}")
    print(f"汇总: {summary_file}")
    print(f"输出目录: {output_dir}/")

def main():
    # 示例 URL 列表
    urls = [
        "https://mp.weixin.qq.com/s/737HuRVg6ExtgWa_fWfmGw",
        # 可以添加更多 URL
    ]

    # 执行批量抓取
    scrape_batch(urls, output_dir="batch_output")

if __name__ == "__main__":
    main()
