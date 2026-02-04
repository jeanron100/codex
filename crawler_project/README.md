# 调研型爬取项目（模板）

本项目用于**调研型数据爬取**，重点说明：常见反爬策略、应对方案、以及以 `xueqiu.com`、`zhihu.com`、`mp.weixin.com` 为例的实现思路（含示例代码骨架）。

> ⚠️ 仅供学习与研究。请严格遵守法律法规、服务条款以及 robots.txt。任何商业用途与高频爬取行为均可能违法或违反服务条款。

## 目录结构

```
./crawler_project
  ├── README.md
  ├── requirements.txt
  └── scripts
      ├── xueqiu_requests.py
      ├── zhihu_cloudscraper.py
      └── weixin_mp_requests.py
```

## 通用流程建议

1. **明确目标与合规性**：确认数据用途与合法合规范围。
2. **分析页面与请求**：区分静态内容与动态内容（XHR/GraphQL）。
3. **确定方案**：
   - 静态页面：`requests + lxml/bs4`
   - 动态页面：`Playwright/Selenium`
   - 复杂反爬：`cloudscraper/curl-cffi` 或浏览器自动化
4. **限速与容错**：随机延迟、重试、异常处理、速率控制。
5. **存储与追踪**：日志、去重、缓存策略。

## 反爬策略与应对简表

| 反爬手段 | 典型表现 | 应对方案 |
| --- | --- | --- |
| IP 限制 | 高频请求被封 | 代理池、限速、分布式 |
| UA 检测 | 返回异常内容 | 随机/真实 UA + 完整 headers |
| JS 渲染 | HTML 无目标内容 | Playwright/Selenium、抓 API |
| Cookie/Session | 401/403 | 先访问首页获取 Cookie |
| 验证码 | 返回验证页面 | OCR/打码平台/行为模拟 |
| 频率限制 | 429 | 延迟+退避算法 |
| 指纹识别 | 自动化被识别 | stealth / 修改 webdriver 属性 |

---

# 站点解析与示例

## 1) xueqiu.com（雪球）

**主要特征**
- 首页必须先访问以获取 Cookie
- API 请求需要合理 Referer
- 高频请求会限制

**建议方案**
- 先访问首页 -> 获取 Cookie -> 调用 API
- 使用 `requests.Session()` 复用 Cookie
- 控制频率 + 随机延迟

示例代码：`scripts/xueqiu_requests.py`

---

## 2) zhihu.com（知乎）

**主要特征**
- Cloudflare 防护
- API 可能有签名参数
- 部分内容需登录

**建议方案**
- 简单页面：`cloudscraper`
- 复杂页面：`Playwright + stealth`
- API：需逆向签名（示例中保留接口位置）

示例代码：`scripts/zhihu_cloudscraper.py`

---

## 3) mp.weixin.com（微信公众号）

**主要特征**
- 内容页可直接访问，但反爬较严格
- 可能需要 Cookie/登录
- 频率限制明显

**建议方案**
- 控制频率、携带合理 headers
- 通过浏览器自动化进行访问
- 注意合法合规与数据使用范围

示例代码：`scripts/weixin_mp_requests.py`

---

## 运行示例

> 下面示例仅展示**脚本调用方式**。真实运行需遵守站点条款与限速策略。

```bash
python scripts/xueqiu_requests.py
python scripts/zhihu_cloudscraper.py
python scripts/weixin_mp_requests.py
```
