"""Collect the last N days of items from all feeds into raw/YYYY-MM-DD.json.

Usage:  python tools/collect.py [days]      (default 2)
        python tools/collect.py --check     (just report feed health)
"""
from __future__ import annotations

import json
import sys
import time
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

import feedparser

sys.path.insert(0, str(Path(__file__).parent))
from feeds import FEEDS  # noqa: E402

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36"
RAW_DIR = Path(__file__).parent.parent / "raw"


def _strip(text: str) -> str:
    out, in_tag = [], False
    for ch in text or "":
        if ch == "<":
            in_tag = True
        elif ch == ">":
            in_tag = False
        elif not in_tag:
            out.append(ch)
    return " ".join("".join(out).split())


def _when(entry) -> datetime | None:
    p = getattr(entry, "published_parsed", None) or getattr(entry, "updated_parsed", None)
    return datetime.fromtimestamp(time.mktime(p), tz=timezone.utc) if p else None


def fetch(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=25) as r:
        return feedparser.parse(r.read())


def main() -> None:
    check = "--check" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    days = int(args[0]) if args else 2
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)

    collected: list[dict] = []
    for section, feeds in FEEDS.items():
        for source, url in feeds:
            try:
                parsed = fetch(url)
            except Exception as e:  # noqa: BLE001
                print(f"FAIL  {source:24} {str(e)[:50]}")
                continue
            recent = 0
            for e in parsed.entries:
                when = _when(e)
                if when and when < cutoff:
                    continue
                recent += 1
                collected.append({
                    "section": section,
                    "source": source,
                    "title": _strip(getattr(e, "title", "")),
                    "link": getattr(e, "link", ""),
                    "published": when.isoformat() if when else None,
                    "summary": _strip(getattr(e, "summary", ""))[:1200],
                })
            print(f"OK    {source:24} {len(parsed.entries):>3} entries, {recent:>3} in last {days}d")

    if check:
        return
    RAW_DIR.mkdir(exist_ok=True)
    out = RAW_DIR / f"{datetime.now().strftime('%Y-%m-%d')}.json"
    out.write_text(json.dumps(collected, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"\nSaved {len(collected)} items -> {out}")


if __name__ == "__main__":
    main()

