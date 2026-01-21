#!/usr/bin/env python3
from playwright.sync_api import sync_playwright
import json
import time

def scrape_wechat_article_ordered(url):
    """使用Playwright抓取微信公众号文章（保持原始顺序）"""
    result = {
        "url": url,
        "title": "",
        "content": [],  # 现在是按顺序的元素数组
        "timestamp": time.time()
    }

    with sync_playwright() as p:
        # 启动浏览器
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # 设置用户代理，模拟微信浏览器
        page.set_extra_http_headers({
            "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0 Mobile/15E148 Safari/604.1"
        })

        try:
            print(f"🌐 访问页面: {url}")
            page.goto(url, wait_until="networkidle", timeout=60000)

            # 等待页面加载
            time.sleep(3)

            # 获取标题
            try:
                title_selectors = [
                    "#activity-name",
                    ".rich_media_title",
                    "h1",
                    "title"
                ]
                for selector in title_selectors:
                    try:
                        title_element = page.query_selector(selector)
                        if title_element:
                            result["title"] = title_element.inner_text().strip()
                            print(f"✅ 找到标题: {result['title']}")
                            break
                    except:
                        continue
            except Exception as e:
                print(f"⚠️ 获取标题失败: {e}")

            # 获取正文内容 - 按DOM顺序
            try:
                page.wait_for_selector("#js_content", timeout=30000)

                content_selectors = [
                    "#js_content",
                    ".rich_media_content",
                    ".rich_media_area_primary"
                ]

                for selector in content_selectors:
                    try:
                        content_element = page.query_selector(selector)
                        if content_element:
                            print(f"✅ 使用选择器: {selector}")

                            # 使用JavaScript直接提取所有元素并返回结果
                            extraction_result = content_element.evaluate("""el => {
                                const walker = document.createTreeWalker(
                                    el,
                                    NodeFilter.SHOW_ELEMENT,
                                    {
                                        acceptNode: (node) => {
                                            const tag = node.tagName.toLowerCase();
                                            if (tag === 'p' || tag === 'img') {
                                                return NodeFilter.FILTER_ACCEPT;
                                            }
                                            return NodeFilter.FILTER_SKIP;
                                        }
                                    }
                                );
                                const results = [];
                                let current = walker.currentNode;
                                while (current) {
                                    if (current.tagName.toLowerCase() === 'img') {
                                        const src = current.getAttribute('data-src') || current.getAttribute('src');
                                        if (src && src.startsWith('http')) {
                                            results.push({
                                                type: 'image',
                                                url: src
                                            });
                                        }
                                    } else if (current.tagName.toLowerCase() === 'p') {
                                        const text = current.textContent.trim();
                                        if (text && text.length > 5) {
                                            results.push({
                                                type: 'paragraph',
                                                text: text
                                            });
                                        }
                                    }
                                    current = walker.nextNode();
                                }
                                return results;
                            }""")

                            # 直接使用JavaScript返回的结果
                            element_count = 0
                            for item in extraction_result:
                                try:
                                    if item['type'] == 'image':
                                        result["content"].append({
                                            "type": "image",
                                            "content": {
                                                "url": item['url'],
                                                "alt": "图片"
                                            }
                                        })
                                        element_count += 1
                                        print(f"  📷 图片 {element_count}: {item['url'][:80]}...")

                                    elif item['type'] == 'paragraph':
                                        result["content"].append({
                                            "type": "paragraph",
                                            "content": [
                                                {
                                                    "c": item['text'],
                                                    "t": "text"
                                                }
                                            ]
                                        })
                                        element_count += 1
                                        print(f"  📝 段落 {element_count}: {item['text'][:60]}...")

                                except Exception as e:
                                    print(f"  ⚠️ 处理元素失败: {e}")
                                    continue

                            print(f"✅ 提取完成: {element_count} 个元素")
                            break

                    except Exception as e:
                        print(f"⚠️ 选择器 {selector} 失败: {e}")
                        continue

            except Exception as e:
                print(f"⚠️ 获取内容失败: {e}")

            # 保存完整HTML用于调试
            html = page.content()
            result["html_length"] = len(html)

            browser.close()
            return result

        except Exception as e:
            print(f"❌ 抓取失败: {e}")
            browser.close()
            return None

if __name__ == "__main__":
    url = "https://mp.weixin.qq.com/s/737HuRVg6ExtgWa_fWfmGw"
    print(f"🚀 开始抓取微信公众号文章（保持原始顺序）")
    print(f"URL: {url}")
    print("=" * 80)

    result = scrape_wechat_article_ordered(url)

    if result:
        print("\n" + "=" * 80)
        print("✅ 抓取成功!")
        print(f"标题: {result['title']}")
        print(f"内容元素数: {len(result['content'])}")

        # 统计元素类型
        paragraph_count = sum(1 for el in result['content'] if el['type'] == 'paragraph')
        image_count = sum(1 for el in result['content'] if el['type'] == 'image')
        print(f"  - 段落: {paragraph_count}")
        print(f"  - 图片: {image_count}")

        # 保存结果
        output_file = "/tmp/wechat_article_ordered.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

        print(f"\n💾 结果已保存到: {output_file}")

        # 显示部分内容
        print("\n📝 内容预览:")
        for i, el in enumerate(result["content"][:5], 1):
            if el['type'] == 'paragraph':
                text = el['content'][0]['c']
                print(f"{i}. [段落] {text[:100]}...")
            else:
                print(f"{i}. [图片] {el['content']['url'][:80]}...")

        if len(result['content']) > 5:
            print(f"... 还有 {len(result['content']) - 5} 个元素")
    else:
        print("❌ 抓取失败")
