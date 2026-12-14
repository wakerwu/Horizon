#!/usr/bin/env python3
"""源体检 v3：先探 Reddit 镜像候选，再跑生产抓取器（用真实 data/config.github.json）。

不写日报、不发布、不碰 docs/。
"""
import asyncio
import json
import sys
from datetime import datetime, timedelta, timezone

import feedparser
import httpx

from src.models import SourcesConfig
from src.scrapers.github import GitHubScraper
from src.scrapers.rss import RSSScraper

CONFIG = "data/config.github.json"
UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)

MIRRORS = [
    ("redlib catsarch", "https://redlib.catsarch.com/r/LocalLLaMA/hot.rss"),
    ("redlib perennialte", "https://redlib.perennialte.ch/r/LocalLLaMA/hot.rss"),
    ("redlib freedit", "https://redlib.freedit.eu/r/LocalLLaMA/hot.rss"),
    ("opnxng", "https://l.opnxng.com/r/LocalLLaMA/hot.rss"),
    ("safereddit", "https://safereddit.com/r/LocalLLaMA/.rss"),
    ("reddit toprss", "https://www.reddit.com/r/LocalLLaMA/top/.rss?t=day"),
]


def newest(entries):
    for e in entries:
        for key in ("published_parsed", "updated_parsed"):
            if e.get(key):
                return datetime(*e[key][:6], tzinfo=timezone.utc)
    return None


async def probe_mirrors(client):
    print("-- Reddit 镜像候选 --")
    for name, url in MIRRORS:
        try:
            r = await client.get(url, headers={"User-Agent": UA, "Accept": "*/*"})
            if r.status_code != 200:
                print(f"  {name:20s} HTTP {r.status_code}")
                continue
            d = feedparser.parse(r.content)
            t = newest(d.entries)
            age = f"最新 {t:%m-%d %H:%M}Z（{(datetime.now(timezone.utc) - t).total_seconds()/3600:.1f}h 前）" if t else "无日期"
            print(f"  {name:20s} HTTP 200  条目 {len(d.entries):3d}  {age}")
        except Exception as exc:
            print(f"  {name:20s} 异常 {type(exc).__name__}: {exc}")


def show(name, result):
    print(f"\n===== {name}: {len(result.items)} 条 =====")
    for key, err in getattr(result, "failures", {}).items():
        print(f"  [失败] {key}: {err}")
    for it in result.items[:10]:
        print(f"  {str(it.title)[:60]}")


async def main():
    cfg = SourcesConfig.model_validate(json.load(open(CONFIG, encoding="utf-8"))["sources"])
    since = datetime.now(timezone.utc) - timedelta(hours=24)
    print(f"体检时间 {datetime.now(timezone.utc):%Y-%m-%d %H:%M}Z")
    print(f"配置：rss={len(cfg.rss)} 个，github={len(cfg.github or [])} 个，"
          f"reddit={'开' if cfg.reddit.enabled else '关'}，"
          f"ossinsight={'开' if getattr(cfg.ossinsight, 'enabled', False) else '关'}\n")

    async with httpx.AsyncClient(timeout=45.0, follow_redirects=True) as client:
        await probe_mirrors(client)
        rss = await RSSScraper(cfg.rss, client).fetch(since)
        show("RSS（生产配置）", rss)
        if cfg.github:
            show("GitHub（生产配置）", await GitHubScraper(cfg.github, client).fetch(since))
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
