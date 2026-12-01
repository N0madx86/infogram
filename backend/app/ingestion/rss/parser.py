from datetime import datetime

import feedparser
import requests


def parse_feed(source: dict) -> list[dict]:
    response = requests.get(
        source["url"],
        timeout=15,
        headers={"User-Agent": "Mozilla/5.0 infoGram/1.0"}
    )
    response.raise_for_status()

    parsed_feed = feedparser.parse(response.content)

    if not parsed_feed.entries:
        raise ValueError(
            f"No entries returned. HTTP status: {response.status_code}"
        )

    items = []

    for entry in parsed_feed.entries:
        title = (entry.get("title") or "").strip()
        url = (entry.get("link") or "").strip()

        if not title or not url:
            continue

        content = ""

        entry_content = entry.get("content") or []

        if entry_content:
            content = entry_content[0].get("value") or ""
        else:
            content = entry.get("summary") or ""

        published_at = None
        published_parsed = entry.get("published_parsed")

        if published_parsed:
            published_at = datetime(*published_parsed[:6])

        items.append({
            "source_name": source["name"],
            "source_type": source["type"],
            "title": title,
            "url": url,
            "content": content,
            "content_type": "rss_content" if content else None,
            "published_at": published_at
        })

    return items