#!/usr/bin/env python3
"""
分析图片中的图表数据
"""
import asyncio
import json
import sys
import os
from pathlib import Path

# 加载.env文件
from dotenv import load_dotenv

# 尝试多个可能的.env路径
env_paths = [
    Path('/Users/blebleman/sync/文章改写/content-rewrite/backend/.env'),
    Path(__file__).parent / '.env'
]

env_loaded = False
for env_path in env_paths:
    if env_path.exists():
        load_dotenv(env_path)
        env_loaded = True
        break

if not env_loaded:
    print("⚠️ 警告: 未找到.env文件，请确保API密钥已配置")

# 添加项目路径
backend_path = Path('/Users/blebleman/sync/文章改写/content-rewrite/backend')
sys.path.insert(0, str(backend_path))

from app.services.siliconflow_service import SiliconFlowService
from app.core.config import Settings

async def analyze_images():
    """分析文章中的图片"""
    # 读取解析结果
    with open('data/parsed_article.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 提取所有图片
    images = []
    for i, element in enumerate(data['content']):
        if element['type'] == 'image':
            images.append({
                "url": element['content']['url'],
                "position": i  # 在原文中的位置
            })

    print(f"📊 发现 {len(images)} 张图片，开始分析...")
    print("=" * 80)

    if not images:
        print("⚠️ 未发现图片")
        return

    # 初始化服务
    settings = Settings()
    service = SiliconFlowService(settings)

    # 分析图片
    try:
        result = await service.extract_images(images)
        print(f"\n✅ 分析完成!")
        print(f"图表数量: {result.chart_count}")
        print(f"总图片数: {len(result.results)}")

        # 保存分析结果
        analysis_data = {
            "title": data['title'],
            "url": data['url'],
            "total_images": len(images),
            "chart_count": result.chart_count,
            "results": []
        }

        for r in result.results:
            analysis_data["results"].append({
                "image_url": r.image_url,
                "position": r.position,
                "is_chart": r.is_chart,
                "analysis": r.analysis,
                "chart_data": r.chart_data.dict() if r.chart_data else None
            })

        with open('data/image_analysis.json', 'w', encoding='utf-8') as f:
            json.dump(analysis_data, f, ensure_ascii=False, indent=2)

        print(f"分析结果已保存到: data/image_analysis.json")

        # 显示图表详情
        chart_count = 0
        for r in result.results:
            if r.is_chart:
                chart_count += 1
                print(f"\n📈 图表 {chart_count}:")
                print(f"  位置: {r.position}")
                print(f"  类型: {r.analysis.get('chart_type', 'N/A')}")
                print(f"  标题: {r.analysis.get('title', 'N/A')}")
                print(f"  置信度: {r.analysis.get('confidence', 0):.2f}")

                if r.analysis.get('markdown_table'):
                    print(f"  Markdown表格: {r.analysis['markdown_table'][:100]}...")

    except Exception as e:
        print(f"❌ 分析失败: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(analyze_images())
