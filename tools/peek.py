"""Print raw items for reading: python tools/peek.py <section-prefix> [filter-ai]"""
import json
import re
import sys
from pathlib import Path

raw = sorted((Path(__file__).parent.parent / "raw").glob("*.json"))[-1]
items = json.loads(raw.read_text(encoding="utf-8"))
prefix = sys.argv[1].lower() if len(sys.argv) > 1 else ""
ai_only = len(sys.argv) > 2
kw = re.compile(r"\bAI\b|artificial intelligence|machine learning|algorithm|LLM|large language|generative|chatbot|agent|neural|deep learning|predict", re.I)

for i in items:
    if not i["section"].lower().startswith(prefix):
        continue
    if ai_only and not kw.search(i["title"] + " " + i["summary"]):
        continue
    day = (i["published"] or "")[:10]
    print(f"- [{i['source']}] {i['title']} | {day} | {i['link']}")
    print(f"    {i['summary'][:240]}")
