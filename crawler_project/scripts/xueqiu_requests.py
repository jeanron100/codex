"""雪球示例：先访问首页获取 Cookie，再请求 API。"""
from __future__ import annotations

import json
import time
from dataclasses import dataclass
from typing import Any, Dict

import requests


@dataclass
class XueqiuCrawler:
    base_url: str = "https://xueqiu.com"
    api_url: str = "https://stock.xueqiu.com/v5/stock/quote.json"

    def __post_init__(self) -> None:
        self.session = requests.Session()
        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/122.0.0.0 Safari/537.36"
            ),
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
            "Referer": self.base_url + "/",
        }

    def warm_up(self) -> None:
        """访问首页以获取必要的 Cookie。"""
        self.session.get(self.base_url, headers=self.headers, timeout=10)
        time.sleep(1.5)

    def fetch_quote(self, symbol: str) -> Dict[str, Any]:
        if not self.session.cookies:
            self.warm_up()

        params = {"symbol": symbol}
        headers = self.headers | {"Referer": f"{self.base_url}/S/{symbol}"}
        response = self.session.get(self.api_url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        return response.json()


if __name__ == "__main__":
    crawler = XueqiuCrawler()
    data = crawler.fetch_quote("SH600519")
    print(json.dumps(data, ensure_ascii=False, indent=2))
