"""AI Pulse: a viewer for daily AI digests (healthcare/pharma, research, general AI).

Digests are markdown files in digests/YYYY-MM-DD.md, written and pushed daily.
Discussion notes live in notes/*.md. The app only reads files; no keys, no DB.
"""
from __future__ import annotations

import re
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).parent
DIGESTS = ROOT / "digests"
NOTES = ROOT / "notes"

st.set_page_config(page_title="AI Pulse", page_icon="🧬", layout="wide")


@st.cache_data(ttl=300)
def load(folder: str) -> dict[str, str]:
    path = ROOT / folder
    if not path.exists():
        return {}
    files = sorted(path.glob("*.md"), reverse=True)
    return {f.stem: f.read_text(encoding="utf-8") for f in files}


def sections(md: str) -> dict[str, str]:
    """Split a digest into its '## ' sections (text before the first is 'Overview')."""
    parts = re.split(r"^## ", md, flags=re.M)
    out = {"Overview": parts[0]}
    for p in parts[1:]:
        title, _, body = p.partition("\n")
        out[title.strip()] = body
    return out


def digest_view(digests: dict[str, str], label: str = "Date") -> None:
    if not digests:
        st.info("Nothing here yet.")
        return
    day = st.sidebar.selectbox(label, list(digests.keys()))
    parts = sections(digests[day])
    choice = st.radio("Section", list(parts.keys()), horizontal=True, key=f"sec_{label}")
    st.markdown(parts[choice] if choice != "Overview" else digests[day].split("\n## ")[0])


def search_view(digests: dict[str, str]) -> None:
    q = st.text_input("Search all digests", placeholder="e.g. radiology, AlphaFold, FDA")
    if not q:
        st.caption(f"{len(digests)} digest(s) in the archive.")
        return
    hits = 0
    for day, md in digests.items():
        for block in re.split(r"\n(?=- |### )", md):
            if q.lower() in block.lower():
                hits += 1
                st.markdown(f"**{day}**\n\n{block.strip()}")
                st.divider()
    if not hits:
        st.info("No matches.")


def notes_view(notes: dict[str, str]) -> None:
    if not notes:
        st.info("No discussion notes saved yet.")
        return
    name = st.selectbox("Note", list(notes.keys()))
    st.markdown(notes[name])


def main() -> None:
    st.sidebar.title("🧬 AI Pulse")
    page = st.sidebar.radio("Go to", ["Daily digest", "Monthly archive", "Search", "Discussion notes"])
    digests, notes, archive = load("digests"), load("notes"), load("archive")
    st.title("🧬 AI Pulse")
    if page == "Daily digest":
        digest_view(digests)
    elif page == "Monthly archive":
        digest_view(archive, label="Month")
    elif page == "Search":
        search_view({**digests, **archive})
    else:
        notes_view(notes)


main()
