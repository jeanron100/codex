"""微信公众号示例：控制频率 + 合理 headers（可能仍需登录/验证码）。"""
from __future__ import annotations

import time
from dataclasses import dataclass

import requests
from bs4 import BeautifulSoup


@dataclass
class WeixinMPCrawler:
    base_url: str = "https://mp.weixin.com"

    def __post_init__(self) -> None:
        self.session = requests.Session()
        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/122.0.0.0 Safari/537.36"
            ),
            "Accept": "text/html,application/xhtml+xml",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
            "Referer": self.base_url + "/",
        }

    def fetch_article(self, url: str) -> dict:
        """抓取文章标题与正文（可能需要 Cookie/登录）。"""
        response = self.session.get(url, headers=self.headers, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "lxml")
        title = soup.find("h1")
        content = soup.select_one("#js_content")

        return {
            "title": title.get_text(strip=True) if title else "",
            "content": content.get_text("\n", strip=True) if content else "",
        }


if __name__ == "__main__":
    crawler = WeixinMPCrawler()

    # 示例文章地址（请替换为你的合法目标链接）
    example_url = "https://mp.weixin.com/s/EXAMPLE_ARTICLE_ID"

    try:
        data = crawler.fetch_article(example_url)
        print("标题:", data["title"])
        print("内容长度:", len(data["content"]))
    except Exception as exc:
        print("请求失败：", exc)

    time.sleep(1.0)
