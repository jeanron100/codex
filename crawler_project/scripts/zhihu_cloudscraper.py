"""知乎示例：使用 cloudscraper 处理 Cloudflare 质询。"""
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Dict

import cloudscraper


@dataclass
class ZhihuCrawler:
    base_url: str = "https://www.zhihu.com"

    def __post_init__(self) -> None:
        self.session = cloudscraper.create_scraper(
            browser={
                "browser": "chrome",
                "platform": "windows",
                "mobile": False,
            }
        )
        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/122.0.0.0 Safari/537.36"
            ),
            "Accept": "text/html,application/json",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
            "Referer": self.base_url,
        }

    def fetch_question_html(self, question_id: str) -> str:
        url = f"{self.base_url}/question/{question_id}"
        response = self.session.get(url, headers=self.headers, timeout=15)
        response.raise_for_status()
        return response.text

    def fetch_question_api(self, question_id: str) -> Dict[str, Any]:
        """注意：真实 API 可能需要签名参数，此处仅示例结构。"""
        url = f"{self.base_url}/api/v4/questions/{question_id}"
        response = self.session.get(url, headers=self.headers, timeout=15)
        response.raise_for_status()
        return response.json()


if __name__ == "__main__":
    crawler = ZhihuCrawler()
    html = crawler.fetch_question_html("12345678")
    print("HTML length:", len(html))

    try:
        api_data = crawler.fetch_question_api("12345678")
        print(json.dumps(api_data, ensure_ascii=False, indent=2))
    except Exception as exc:
        print("API 请求失败：", exc)
