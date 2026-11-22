# AI Pulse

A daily digest of AI news with a focus on healthcare and pharma, plus research papers and general AI.

- `tools/collect.py` pulls the last few days from ~17 feeds (STAT, BioPharma Dive, Endpoints, arXiv, medRxiv, Nature Medicine, lab blogs, ...) into `raw/` (not committed).
- Digests are written as `digests/YYYY-MM-DD.md` with sections: Healthcare & Pharma, Research Papers, General AI, Paper of the Day.
- `notes/` holds saved discussions about specific papers.
- `streamlit_app.py` is a read-only viewer with a date archive and search.

```bash
pip install -r requirements.txt
python tools/collect.py 3      # collect the last 3 days
streamlit run streamlit_app.py
```

Summaries are paraphrased with links back to the original source.
