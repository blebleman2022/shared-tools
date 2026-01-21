"""
配置文件
"""

# 浏览器配置
BROWSER_CONFIG = {
    "headless": True,  # 是否无头模式
    "timeout": 60000,  # 页面加载超时时间（毫秒）
    "user_agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0 Mobile/15E148 Safari/604.1"
}

# 选择器配置
SELECTORS = {
    "content": [
        "#js_content",
        ".rich_media_content",
        ".rich_media_area_primary",
        "main",
        "article"
    ],
    "title": [
        "#activity-name",
        ".rich_media_title",
        "h1",
        "title"
    ]
}

# 提取配置
EXTRACT_CONFIG = {
    "min_text_length": 5,  # 最小文本长度
    "wait_time": 3,  # 页面加载后额外等待时间（秒）
    "delay_between_requests": 3,  # 请求间延迟（秒）
}

# 输出配置
OUTPUT_CONFIG = {
    "encoding": "utf-8",
    "ensure_ascii": False,
    "indent": 2
}
