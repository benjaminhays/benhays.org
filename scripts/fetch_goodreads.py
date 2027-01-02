#!/usr/bin/env python3
"""Refresh data/goodreads.json from the public piratereads API.

Usage: python3 scripts/fetch_goodreads.py

The homepage bookshelf partial reads data/goodreads.json at build time, so
running this script and committing the result updates the shelf on the next
Cloudflare Pages build.
"""

import json
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USER_ID = "190807552"
PROFILE = "https://www.goodreads.com/user/show/190807552-benjamin-hays"
API = "https://api.piratereads.com"
RECENT_LIMIT = 4
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "goodreads.json"


def get(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "benhays.org-shelf/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def book(b: dict) -> dict:
    out = {
        "title": b.get("book_title", "").strip(),
        "author": b.get("book_author", "").strip(),
        "cover": b.get("book_cover_medium") or b.get("book_cover_small") or "",
        "link": b.get("book_link") or "",
    }
    rating = b.get("rating")
    if isinstance(rating, (int, float)) and rating > 0:
        out["rating"] = int(rating)
    if b.get("review_published_on"):
        out["finished"] = b["review_published_on"]
    review = (b.get("review_text") or "").strip()
    if review:
        out["review"] = review
    return out


def previous() -> dict | None:
    try:
        return json.loads(OUT.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def main() -> int:
    reading = get(f"{API}/{USER_ID}/currently-reading").get("books") or []
    read = get(f"{API}/{USER_ID}/read?per_page=30").get("books") or []

    read.sort(key=lambda b: b.get("review_published_on") or "", reverse=True)

    data = {
        "profile": PROFILE,
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "currently_reading": [book(b) for b in reading],
        "recently_read": [book(b) for b in read[:RECENT_LIMIT]],
    }

    # Keep the previous "updated" date when nothing else changed, so a scheduled run with no
    # new books leaves the file untouched and the workflow makes no commit.
    old = previous()
    strip = lambda d: {k: v for k, v in d.items() if k != "updated"}
    if old is not None and strip(old) == strip(data) and old.get("updated"):
        data["updated"] = old["updated"]

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(data['currently_reading'])} reading, {len(data['recently_read'])} recent)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
