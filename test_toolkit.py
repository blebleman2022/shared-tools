#!/usr/bin/env python3
"""
测试共享工具库
"""

import sys
import os

def test_playwright_scraper():
    """测试 Playwright Scraper"""
    print("🧪 测试 Playwright Scraper...")
    
    try:
        # 添加路径
        scraper_path = os.path.join(os.path.expanduser('~'), 'shared-tools', 'playwright-scraper')
        sys.path.insert(0, scraper_path)
        
        # 尝试导入
        from playwright_scraper_ordered import scrape_wechat_article_ordered
        print("  ✅ 导入成功")
        
        # 检查函数
        if callable(scrape_wechat_article_ordered):
            print("  ✅ 函数可调用")
        else:
            print("  ❌ 函数不可调用")
            return False
        
        print("  ✅ 测试通过\n")
        return True
        
    except ImportError as e:
        print(f"  ❌ 导入失败: {e}\n")
        return False
    except Exception as e:
        print(f"  ❌ 测试失败: {e}\n")
        return False

def test_file_structure():
    """测试文件结构"""
    print("📁 检查文件结构...")
    
    base_path = os.path.expanduser('~/shared-tools/playwright-scraper')
    
    required_files = [
        'playwright_scraper_ordered.py',
        '__init__.py',
        'requirements.txt',
        'README.md',
        'examples/basic_usage.py',
        'examples/batch_scrape.py',
        'examples/api_server.py'
    ]
    
    all_exist = True
    for file in required_files:
        full_path = os.path.join(base_path, file)
        if os.path.exists(full_path):
            print(f"  ✅ {file}")
        else:
            print(f"  ❌ {file} (缺失)")
            all_exist = False
    
    if all_exist:
        print("  ✅ 所有文件存在\n")
    else:
        print("  ⚠️ 部分文件缺失\n")
    
    return all_exist

def main():
    print("=" * 60)
    print("🧪 共享工具库测试")
    print("=" * 60 + "\n")
    
    results = []
    
    # 测试文件结构
    results.append(test_file_structure())
    
    # 测试 Playwright Scraper
    results.append(test_playwright_scraper())
    
    # 总结
    print("=" * 60)
    if all(results):
        print("✅ 所有测试通过!")
    else:
        print("⚠️ 部分测试失败")
    print("=" * 60)

if __name__ == "__main__":
    main()
