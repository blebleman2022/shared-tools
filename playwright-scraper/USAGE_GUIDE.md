# 使用指南

## 🎯 快速开始

### 第一步：安装

```bash
cd ~/shared-tools/playwright-scraper

# 运行自动安装脚本
./setup.sh

# 或手动安装
pip3 install -r requirements.txt
playwright install
```

### 第二步：测试

```bash
# 运行基本示例
python3 examples/basic_usage.py
```

### 第三步：集成到项目

```python
# 在你的项目中
import sys
sys.path.append('~/shared-tools/playwright-scraper')

from playwright_scraper_ordered import scrape_wechat_article_ordered

result = scrape_wechat_article_ordered("https://example.com/article")
print(result)
```

## 📋 详细用法

### 1. 基本抓取

```python
from playwright_scraper_ordered import scrape_wechat_article_ordered
import json

def scrape_single_url(url):
    result = scrape_wechat_article_ordered(url)
    
    if result:
        # 处理结果
        title = result['title']
        content = result['content']
        
        # 统计信息
        paragraphs = [el for el in content if el['type'] == 'paragraph']
        images = [el for el in content if el['type'] == 'image']
        
        print(f"标题: {title}")
        print(f"段落: {len(paragraphs)}")
        print(f"图片: {len(images)}")
        
        return result
    return None

# 使用
url = "https://mp.weixin.qq.com/s/example"
result = scrape_single_url(url)
```

### 2. 批量抓取

```python
import os
from playwright_scraper_ordered import scrape_wechat_article_ordered
import json
import time

def batch_scrape(urls, output_dir="output"):
    os.makedirs(output_dir, exist_ok=True)
    
    for i, url in enumerate(urls, 1):
        print(f"[{i}/{len(urls)}] 抓取: {url}")
        
        result = scrape_wechat_article_ordered(url)
        
        if result:
            filename = f"{output_dir}/article_{i:03d}.json"
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(result, f, ensure_ascii=False, indent=2)
            print(f"  ✅ 已保存: {filename}")
        
        # 避免被限流
        time.sleep(3)

# 使用
urls = [
    "https://mp.weixin.qq.com/s/url1",
    "https://mp.weixin.qq.com/s/url2",
    "https://mp.weixin.qq.com/s/url3"
]

batch_scrape(urls)
```

### 3. 自定义配置

```python
# 修改 config.py
SELECTORS = {
    "content": [
        "#your-content-selector",  # 自定义选择器
        ".post-content"
    ]
}

# 或在代码中修改
content_selectors = [
    "#js_content",
    ".your-custom-selector"
]
```

### 4. 集成到 FastAPI

```python
from fastapi import FastAPI
from pydantic import BaseModel
import asyncio

app = FastAPI(title="Web Scraper API")

class ScrapeRequest(BaseModel):
    url: str

@app.post("/scrape")
async def scrape_endpoint(request: ScrapeRequest):
    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(
        None,
        scrape_wechat_article_ordered,
        request.url
    )
    return {"success": True, "data": result}

@app.get("/health")
async def health():
    return {"status": "ok"}
```

### 5. 集成到 Django

```python
# tasks.py
from celery import Celery
from playwright_scraper_ordered import scrape_wechat_article_ordered

app = Celery('scraper')

@app.task
def scrape_task(url):
    result = scrape_wechat_article_ordered(url)
    
    if result:
        # 保存到数据库或文件
        return result
    return None

# 在视图中调用
from .tasks import scrape_task

def my_view(request):
    url = request.GET.get('url')
    task = scrape_task.delay(url)
    return JsonResponse({"task_id": task.id})
```

## 🔧 高级用法

### 1. 自定义用户代理

```python
from playwright_scraper_ordered import scrape_wechat_article_ordered

def scrape_with_custom_ua(url):
    # 这个需要修改主脚本
    # 在 page.set_extra_http_headers() 中添加自定义 UA
    pass
```

### 2. 添加代理

```python
# 修改脚本中的浏览器启动部分
browser = p.chromium.launch(
    headless=True,
    proxy={"server": "http://proxy:8080"}
)
```

### 3. 处理登录

```python
# 如果需要登录（修改脚本）
page.goto("https://example.com/login")
page.fill("#username", "your_username")
page.fill("#password", "your_password")
page.click("#login_button")
page.wait_for_url("**/dashboard")
```

## 📊 数据处理示例

### 1. 分析文章结构

```python
def analyze_article(result):
    content = result['content']
    
    # 提取所有段落
    paragraphs = [el['content'][0]['c'] for el in content if el['type'] == 'paragraph']
    
    # 提取所有图片
    images = [el['content']['url'] for el in content if el['type'] == 'image']
    
    # 计算统计信息
    total_chars = sum(len(p) for p in paragraphs)
    avg_paragraph_length = total_chars / len(paragraphs) if paragraphs else 0
    
    return {
        "paragraph_count": len(paragraphs),
        "image_count": len(images),
        "total_chars": total_chars,
        "avg_paragraph_length": avg_paragraph_length,
        "paragraphs": paragraphs,
        "images": images
    }

# 使用
result = scrape_wechat_article_ordered(url)
stats = analyze_article(result)
print(stats)
```

### 2. 提取特定内容

```python
def extract_article_info(result):
    content = result['content']
    
    # 查找包含特定关键词的段落
    keywords = ["专业", "分数线", "招生"]
    relevant_paragraphs = []
    
    for el in content:
        if el['type'] == 'paragraph':
            text = el['content'][0]['c']
            if any(kw in text for kw in keywords):
                relevant_paragraphs.append(text)
    
    # 提取所有图片
    images = [el['content']['url'] for el in content if el['type'] == 'image']
    
    return {
        "relevant_content": relevant_paragraphs,
        "images": images
    }
```

## 🚨 最佳实践

### 1. 错误处理

```python
def safe_scrape(url, max_retries=3):
    for attempt in range(max_retries):
        try:
            result = scrape_wechat_article_ordered(url)
            if result:
                return result
        except Exception as e:
            print(f"尝试 {attempt + 1} 失败: {e}")
            if attempt < max_retries - 1:
                time.sleep(5)  # 等待后重试
            else:
                raise
    return None
```

### 2. 限流控制

```python
import time
from functools import wraps

def rate_limit(delay=3):
    def decorator(func):
        last_call = 0
        
        @wraps(func)
        def wrapper(*args, **kwargs):
            nonlocal last_call
            elapsed = time.time() - last_call
            if elapsed < delay:
                time.sleep(delay - elapsed)
            result = func(*args, **kwargs)
            last_call = time.time()
            return result
        return wrapper
    return decorator

# 使用
@rate_limit(delay=5)
def scrape_with_limit(url):
    return scrape_wechat_article_ordered(url)
```

### 3. 缓存结果

```python
import hashlib
import json

def get_cache_path(url):
    url_hash = hashlib.md5(url.encode()).hexdigest()
    return f"cache/{url_hash}.json"

def scrape_with_cache(url):
    cache_path = get_cache_path(url)
    
    # 读取缓存
    if os.path.exists(cache_path):
        with open(cache_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    # 抓取
    result = scrape_wechat_article_ordered(url)
    
    # 保存缓存
    if result:
        os.makedirs(os.path.dirname(cache_path), exist_ok=True)
        with open(cache_path, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
    
    return result
```

## ❓ 常见问题

### Q: 如何处理动态加载的内容？
A: 增加等待时间，或使用 `wait_until="networkidle"`

### Q: 如何提取表格数据？
A: 修改脚本添加表格选择器：`table tr td`

### Q: 如何处理验证码？
A: 建议使用验证码识别服务，或手动处理

### Q: 可以抓取登录后的内容吗？
A: 可以，修改脚本添加登录逻辑

### Q: 如何提高抓取速度？
A: 使用无头模式，减少等待时间，并发抓取（注意限流）

## 📚 更多资源

- [Playwright 官方文档](https://playwright.dev/python/)
- [示例代码](./examples/)
- [完整文档](./README.md)
