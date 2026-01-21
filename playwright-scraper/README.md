# Playwright Web Scraper Toolkit

一个基于 Playwright 的灵活强大的网页抓取工具包，专门设计用于提取结构化数据，特别适用于微信公众号文章。

## ✨ 特性

- ✅ **DOM 顺序提取** - 严格按文档顺序保持图片和段落的位置关系
- ✅ **结构化输出** - 支持 JSON 格式输出
- ✅ **多网站支持** - 可配置选择器适配不同网站
- ✅ **批量处理** - 支持批量抓取多个 URL
- ✅ **易于集成** - 可作为 Python 包使用或独立脚本运行

## 📦 安装

### 1. 克隆或下载工具包
```bash
# 如果使用 git
git clone <your-repo-url>
cd playwright-scraper

# 或直接下载解压
```

### 2. 安装依赖
```bash
pip install -r requirements.txt

# 安装 Playwright 浏览器
playwright install
```

## 🚀 快速开始

### 基本使用

```python
from playwright_scraper_ordered import scrape_wechat_article_ordered
import json

# 抓取网页
result = scrape_wechat_article_ordered("https://mp.weixin.qq.com/s/example")

# 查看结果
print(f"标题: {result['title']}")
print(f"段落数: {sum(1 for el in result['content'] if el['type'] == 'paragraph')}")
print(f"图片数: {sum(1 for el in result['content'] if el['type'] == 'image')}")

# 保存结果
with open('output.json', 'w', encoding='utf-8') as f:
    json.dump(result, f, ensure_ascii=False, indent=2)
```

### 运行示例

```bash
# 基本使用示例
python examples/basic_usage.py

# 批量抓取示例
python examples/batch_scrape.py

# API 服务器示例
python examples/api_server.py
```

## 📊 输出格式

```json
{
  "url": "https://mp.weixin.qq.com/s/example",
  "title": "文章标题",
  "content": [
    {
      "type": "paragraph",
      "content": [
        {
          "c": "段落文本",
          "t": "text"
        }
      ]
    },
    {
      "type": "image",
      "content": {
        "url": "https://example.com/image.jpg",
        "alt": "图片"
      }
    }
  ],
  "timestamp": 1641234567.89
}
```

## 🔧 配置

### 修改选择器

如果需要适配其他网站，可以修改 `playwright_scraper_ordered.py` 中的选择器：

```python
content_selectors = [
    "#js_content",        # 微信文章
    ".post-content",      # 博客文章
    "main",               # 通用选择器
]
```

### 调整等待策略

```python
page.goto(url, wait_until="networkidle", timeout=60000)
time.sleep(3)  # 额外等待时间
```

## 📁 项目结构

```
playwright-scraper/
├── playwright_scraper_ordered.py  # 主脚本
├── __init__.py                    # Python 包初始化
├── requirements.txt               # 依赖列表
├── README.md                      # 说明文档
├── examples/                      # 示例代码
│   ├── basic_usage.py            # 基本使用
│   ├── batch_scrape.py           # 批量抓取
│   └── api_server.py             # API 服务器
└── docs/                        # 文档
    └── README.md                 # 详细文档
```

## 🎯 使用场景

### 1. 内容分析
```python
# 分析文章结构
result = scrape_wechat_article_ordered(url)
paragraphs = [el for el in result['content'] if el['type'] == 'paragraph']
images = [el for el in result['content'] if el['type'] == 'image']

print(f"文章共有 {len(paragraphs)} 个段落")
print(f"文章共有 {len(images)} 张图片")
```

### 2. 数据采集
```python
# 批量采集
urls = ["url1", "url2", "url3"]
for url in urls:
    result = scrape_wechat_article_ordered(url)
    # 处理结果...
```

### 3. API 集成
```python
# 集成到 FastAPI
from fastapi import FastAPI

app = FastAPI()

@app.post("/scrape")
async def scrape(request: ScrapeRequest):
    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(
        None,
        scrape_wechat_article_ordered,
        request.url
    )
    return {"data": result}
```

## ⚠️ 注意事项

1. **遵守网站规则** - 不要频繁抓取，尊重 robots.txt
2. **添加延迟** - 批量抓取时添加延迟避免被限流
3. **处理异常** - 网络请求可能失败，需要异常处理
4. **版权问题** - 仅用于合法用途，尊重版权

## 🔄 更新日志

### v2.0.1
- ✅ 修复 DOM 顺序问题
- ✅ 图片正确穿插在段落中
- ✅ 优化提取算法

### v2.0.0
- ✅ 初始版本
- ✅ 基本抓取功能

## 📝 许可证

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📧 联系方式

如有问题请联系：your-email@example.com
