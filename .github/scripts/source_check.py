#!/usr/bin/env python3
"""源体检 v2：直接跑生产抓取器，用 data/config.github.json 里真实的源配置。

目的：改完配置后，确认每个源在 CI 里到底拿回多少条、哪个还在报错。
不写日报、不发布、不碰 docs/。
"""
import asyncio
import json
import os
import sys
from datetime import datetime, timedelta, timezone

import httpx

from src.models import SourcesConfig
from src.scrapers.github import GitHubScraper
from src.scrapers.ossinsight import OSSInsightScraper
from src.scrapers.rss import RSSScraper

CONFIG = "data/config.github.json"


def show(name, result):
    print(f"\n===== {name}: {len(result.items)} 条 =====")
    for key, err in getattr(result, "failures", {}).items():
        print(f"  [失败] {key}: {err}")
    for it in result.items[:12]:
        ts = ""
        for attr in ("published_at", "created_at", "date"):
            v = getattr(it, attr, None)
            if v:
                ts = f"{v:%m-%d %H:%M}" if hasattr(v, "strftime") else str(v)
                break
        print(f"  {ts:12s} {str(it.title)[:58]}")
    if len(result.items) > 12:
        print(f"  …另 {len(result.items) - 12} 条")


async def main():
    cfg = SourcesConfig.model_validate(json.load(open(CONFIG, encoding="utf-8"))["sources"])
    since = datetime.now(timezone.utc) - timedelta(hours=24)
    print(f"体检时间 {datetime.now(timezone.utc):%Y-%m-%d %H:%M}Z，窗口 since {since:%Y-%m-%d %H:%M}Z")
    print(f"配置：rss={len(cfg.rss)} 个，github={len(cfg.github or [])} 个，"
          f"reddit={'开' if cfg.reddit.enabled else '关'}，ossinsight={'开' if getattr(cfg.ossinsight, 'enabled', False) else '关'}")

    total = 0
    async with httpx.AsyncClient(timeout=60.0, follow_redirects=True) as client:
        rss = await RSSScraper(cfg.rss, client).fetch(since)
        show("RSS", rss)
        total += len(rss.items)

        if cfg.github:
            gh = await GitHubScraper(cfg.github, client).fetch(since)
            show("GitHub", gh)
            total += len(gh.items)

        if getattr(cfg.ossinsight, "enabled", False):
            oss = await OSSInsightScraper(cfg.ossinsight, client).fetch(since)
            show("OSS Insight", oss)
            total += len(oss.items)

    print(f"\n合计 {total} 条（不含 HN / Telegram / Google News）")
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
