"""
Playwright Web Scraper Toolkit

A flexible and powerful web scraping toolkit based on Playwright.
Designed for extracting structured data from web pages, especially WeChat articles.

Features:
- DOM-ordered extraction
- Image and text extraction
- Support for various website structures
- Batch processing capabilities
"""

from .playwright_scraper_ordered import scrape_wechat_article_ordered

__version__ = "2.0.1"
__author__ = "Claude Code"
__all__ = ["scrape_wechat_article_ordered"]
