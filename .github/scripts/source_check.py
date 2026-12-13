#!/usr/bin/env python3
"""源体检：只看能不能拿到东西，不写任何产物。

对每个候选源打印：HTTP 状态 / 条目数 / 最新一条日期 / 错误摘要。
GitHub 用户事件与 release 单独走 API，看 24 小时内有没有真事件。
"""
import os
import sys
from datetime import datetime, timedelta, timezone

import httpx
import feedparser

UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)
TIMEOUT = 30.0

FEEDS = [
    ("[current] Simon Willison", "https://simonwillison.net/atom/everything/"),
    ("[current] TechCrunch AI", "https://techcrunch.com/category/artificial-intelligence/feed/"),
    ("[current] HuggingFace blog", "https://huggingface.co/blog/feed.xml"),
    ("[current] GitHubTrending RSS", "https://mshibanami.github.io/GitHubTrendingRSS/daily/all.xml"),
    ("[current] 量子位", "https://www.qbitai.com/feed"),
    ("[reddit] old.reddit LocalLLaMA", "https://old.reddit.com/r/LocalLLaMA/hot/.rss"),
    ("[reddit] www.reddit LocalLLaMA", "https://www.reddit.com/r/LocalLLaMA/hot/.rss"),
    ("[reddit] rsshub LocalLLaMA", "https://rsshub.app/reddit/subreddit/LocalLLaMA"),
    ("[cand] OpenAI news", "https://openai.com/news/rss.xml"),
    ("[cand] DeepMind blog", "https://deepmind.google/blog/rss.xml"),
    ("[cand] The Verge AI", "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml"),
    ("[cand] Ars Technica", "https://feeds.arstechnica.com/arstechnica/technology-lab"),
    ("[cand] VentureBeat AI", "https://venturebeat.com/category/ai/feed/"),
    ("[cand] arXiv cs.AI", "https://rss.arxiv.org/rss/cs.AI"),
    ("[cand] Lobsters", "https://lobste.rs/rss"),
    ("[cand] MIT Tech Review AI", "https://www.technologyreview.com/topic/artificial-intelligence/feed"),
]

GH_REPOS = ["vllm-project/vllm", "huggingface/transformers", "ollama/ollama", "langchain-ai/langchain"]
GH_USERS = ["karpathy", "simonw", "hwchase17"]


def newest(entries):
    for e in entries:
        for key in ("published_parsed", "updated_parsed"):
            v = e.get(key)
            if v:
                return datetime(*v[:6], tzinfo=timezone.utc)
    return None


def probe_feed(client, name, url):
    try:
        r = client.get(url, headers={"User-Agent": UA, "Accept": "*/*"}, follow_redirects=True)
        status = r.status_code
        if status != 200:
            print(f"{name:32s} HTTP {status}   <-- 不可用")
            return
        d = feedparser.parse(r.content)
        n = len(d.entries)
        t = newest(d.entries)
        age = ""
        if t:
            hours = (datetime.now(timezone.utc) - t).total_seconds() / 3600
            age = f"最新 {t:%Y-%m-%d %H:%M}Z（{hours:.1f}h 前）"
        print(f"{name:32s} HTTP 200  条目 {n:3d}  {age}")
    except Exception as exc:
        print(f"{name:32s} 异常 {type(exc).__name__}: {exc}")


def probe_github(client, token):
    h = {"User-Agent": UA, "Accept": "application/vnd.github+json"}
    if token:
        h["Authorization"] = f"token {token}"
    since = datetime.now(timezone.utc) - timedelta(hours=24)
    print("\n-- GitHub user events（24h 内有 Push/Create/Release/Public/Watch 才算有货）--")
    for u in GH_USERS:
        try:
            r = client.get(f"https://api.github.com/users/{u}/events/public?per_page=30", headers=h)
            if r.status_code != 200:
                print(f"{u:20s} HTTP {r.status_code}")
                continue
            ev = [e for e in r.json() if datetime.strptime(e["created_at"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc) >= since]
            valid = [e for e in ev if e["type"] in {"PushEvent", "CreateEvent", "ReleaseEvent", "PublicEvent", "WatchEvent"}]
            print(f"{u:20s} 24h 事件 {len(ev):2d}，可用 {len(valid):2d}，最新 {ev[0]['created_at'] if ev else '-'} {ev[0]['type'] if ev else ''}")
        except Exception as exc:
            print(f"{u:20s} 异常 {type(exc).__name__}: {exc}")

    print("\n-- GitHub repo releases（24h）--")
    for repo in GH_REPOS:
        try:
            r = client.get(f"https://api.github.com/repos/{repo}/releases?per_page=5", headers=h)
            if r.status_code != 200:
                print(f"{repo:28s} HTTP {r.status_code}")
                continue
            rel = r.json()
            recent = [x for x in rel if x.get("published_at") and datetime.strptime(x["published_at"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc) >= since]
            last = rel[0]["published_at"] if rel else "-"
            print(f"{repo:28s} 24h 新 release {len(recent)}，最近 {last}")
        except Exception as exc:
            print(f"{repo:28s} 异常 {type(exc).__name__}: {exc}")


def main():
    print(f"体检时间 {datetime.now(timezone.utc):%Y-%m-%d %H:%M}Z\n")
    with httpx.Client(timeout=TIMEOUT, follow_redirects=True) as client:
        for name, url in FEEDS:
            probe_feed(client, name, url)
        probe_github(client, os.getenv("GITHUB_TOKEN"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
