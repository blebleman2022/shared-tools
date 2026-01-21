#!/usr/bin/env python3
"""
使用 FastAPI 创建简单的 API 服务器
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import asyncio
from playwright_scraper_ordered import scrape_wechat_article_ordered

app = FastAPI(title="Web Scraper API", version="1.0.0")

class ScrapeRequest(BaseModel):
    url: str

@app.post("/scrape")
async def scrape_url(request: ScrapeRequest):
    """
    抓取网页并返回结构化数据
    """
    try:
        # 在线程池中运行同步函数
        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(
            None,
            scrape_wechat_article_ordered,
            request.url
        )

        if result:
            return {
                "status": "success",
                "data": result
            }
        else:
            raise HTTPException(status_code=500, detail="抓取返回空结果")

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
