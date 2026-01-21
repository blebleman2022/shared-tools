# 共享工具库 (Shared Tools)

这是一个通用工具库，收集了可以在多个项目中复用的工具和脚本。

## 📦 工具列表

### 1. playwright-scraper
基于 Playwright 的网页抓取工具包

**功能:**
- DOM 顺序提取
- 图片和段落结构化提取
- 支持微信公众号文章
- 批量抓取
- API 集成

**快速开始:**
```bash
cd playwright-scraper
./setup.sh
python3 examples/basic_usage.py
```

**文件结构:**
```
playwright-scraper/
├── playwright_scraper_ordered.py  # 主脚本
├── __init__.py                    # Python 包
├── config.py                     # 配置文件
├── requirements.txt              # 依赖
├── setup.sh                      # 安装脚本
├── README.md                     # 说明文档
├── USAGE_GUIDE.md               # 使用指南
├── LICENSE                      # 许可证
├── .gitignore                   # Git 忽略
├── examples/                    # 示例代码
│   ├── basic_usage.py          # 基本使用
│   ├── batch_scrape.py         # 批量抓取
│   └── api_server.py            # API 服务器
└── docs/                       # 文档
    └── README.md
```

**集成到项目:**
```python
import sys
sys.path.append('~/shared-tools/playwright-scraper')

from playwright_scraper_ordered import scrape_wechat_article_ordered

result = scrape_wechat_article_ordered("https://example.com")
```

### 2. image-extractor
基于 VLM 的图片文字提取工具包

**功能:**
- 智能表格识别（98%+ 准确率）
- 图片文字提取
- 三种输出格式（Markdown、Plain、JSON）
- 单张图片和批量处理
- 命令行和 Python 模块双重使用方式

**快速开始:**
```bash
cd image-extractor
bash setup.sh
python3 extract_image_text.py "图片URL"
```

**文件结构:**
```
image-extractor/
├── extract_image_text.py         # 主脚本：单张图片提取
├── analyze_images.py             # 批量图片分析
├── test_extract_image.py         # 功能测试
├── test_specific_image.py        # 详细测试
├── examples.py                    # 使用示例
├── setup.sh                      # 环境设置脚本
├── README.md                     # 工具集总览
├── QUICKSTART.md                # 5分钟快速入门
├── PROJECT_SUMMARY.md            # 项目摘要
├── requirements.txt              # 依赖列表
└── docs/                        # 详细文档
    ├── EXTRACT_IMAGE_USAGE.md
    └── README_IMAGE_EXTRACTOR.md
```

**集成到项目:**
```python
import sys
sys.path.append('~/shared-tools/image-extractor')

from extract_image_text import extract_image_text
import asyncio

result = await extract_image_text("图片URL", output_format="markdown")
print(result["content"])
```

**组合使用示例:**
```python
# 抓取网页 + 提取图片内容
import sys
sys.path.append('~/shared-tools')

from playwright_scraper_ordered import scrape_wechat_article_ordered
from image_extractor.extract_image_text import extract_image_text

# 1. 抓取网页
result = scrape_wechat_article_ordered("https://mp.weixin.qq.com/s/example")

# 2. 提取所有图片中的文字
for element in result['content']:
    if element['type'] == 'image':
        image_url = element['content']['url']
        analysis = await extract_image_text(image_url)
        print(f"图片: {image_url}")
        print(f"内容: {analysis['content']}")
```

## 🚀 使用建议

### 在新项目中使用:
1. 将工具库克隆或下载到本地
2. 添加到项目路径或使用符号链接
3. 在代码中导入使用

### 共享给其他项目:
1. 使用 Git 仓库管理
2. 通过 pip install 可选分发
3. 编写详细文档

## 📝 添加新工具

要添加新工具，请创建新目录并包含：
- 核心脚本/模块
- README.md 说明文档
- requirements.txt 依赖
- examples/ 示例代码
- setup.sh 安装脚本（如需要）

## 🔧 工具维护

- 定期更新依赖
- 修复 bug 和改进功能
- 保持文档同步
- 添加测试用例

---

**位置**: ~/shared-tools/
**版本**: v1.0.0
**许可证**: MIT
