# codex

本仓库提供一个“调研型爬取项目”模板，包含：

- 常见反爬策略与应对方法梳理
- 项目结构与运行流程建议
- 以 **xueqiu.com、zhihu.com、mp.weixin.com** 为例的解析思路与示例代码

> ⚠️ 仅用于学习与研究。请务必遵守目标网站服务条款、robots.txt 和相关法律法规。

## 项目结构

```
./crawler_project
  ├── README.md
  ├── requirements.txt
  └── scripts
      ├── xueqiu_requests.py
      ├── zhihu_cloudscraper.py
      └── weixin_mp_requests.py
```

## 快速开始

```bash
cd crawler_project
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

各站点示例脚本位于 `crawler_project/scripts/` 目录。详情见 `crawler_project/README.md`。
