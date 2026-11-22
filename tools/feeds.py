"""Source feeds for the daily AI digest, grouped by section."""
from __future__ import annotations

ARXIV = "https://export.arxiv.org/api/query?search_query={q}&sortBy=submittedDate&sortOrder=descending&max_results=40"

# section -> list of (source name, feed url)
FEEDS: dict[str, list[tuple[str, str]]] = {
    "Healthcare & Pharma": [
        ("STAT News", "https://www.statnews.com/feed/"),
        ("BioPharma Dive", "https://www.biopharmadive.com/feeds/news/"),
        ("Healthcare Dive", "https://www.healthcaredive.com/feeds/news/"),
        ("MedCity News", "https://medcitynews.com/feed/"),
        ("Nature Medicine", "https://www.nature.com/nm.rss"),
        ("Endpoints News", "https://endpts.com/feed/"),
        ("FDA Press Releases", "https://www.fda.gov/about-fda/contact-fda/stay-informed/rss-feeds/press-releases/rss.xml"),
    ],
    "Research Papers": [
        ("arXiv cs.AI", ARXIV.format(q="cat:cs.AI")),
        ("arXiv cs.LG", ARXIV.format(q="cat:cs.LG")),
        ("arXiv AI in medicine",
         ARXIV.format(q="cat:cs.AI+AND+(abs:clinical+OR+abs:medical+OR+abs:drug+OR+abs:healthcare)")),
        ("arXiv q-bio", ARXIV.format(q="cat:q-bio.BM+OR+cat:q-bio.QM")),
        ("medRxiv", "https://connect.medrxiv.org/medrxiv_xml.php?subject=health_informatics"),
    ],
    "General AI": [
        ("MIT Technology Review", "https://www.technologyreview.com/topic/artificial-intelligence/feed"),
        ("Google DeepMind", "https://deepmind.google/blog/rss.xml"),
        ("OpenAI", "https://openai.com/news/rss.xml"),
        ("Google AI", "https://blog.google/technology/ai/rss/"),
        ("The Verge AI", "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml"),
    ],
}


