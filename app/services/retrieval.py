import os, httpx
from typing import List, Optional
from .citations import make_citation_key
from ..models.schemas import Paper, Author

SEMANTIC_SCHOLAR_URL = (
    "https://api.semanticscholar.org/graph/v1/paper/search?fields=title,authors,year,url,abstract,externalIds"
)
CROSSREF_BASE = "https://api.crossref.org/works/"
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

async def _get(url):
    async with httpx.AsyncClient(timeout=30) as client:
        r = await client.get(url)
        r.raise_for_status()
        return r.json()

async def get_research_papers(query: str, limit: int = 8) -> List[Paper]:
    # 1) Academic search
    url = f"{SEMANTIC_SCHOLAR_URL}&limit={limit}&query={query}"
    data = (await _get(url)).get("data", [])
    papers: List[Paper] = []
    for p in data:
        authors = [Author(name=a.get("name","")) for a in p.get("authors",[])]
        ext = p.get("externalIds") or {}
        doi = ext.get("DOI")
        papers.append(Paper(
            title=p.get("title"),
            year=p.get("year"),
            url=p.get("url"),
            abstract=p.get("abstract"),
            authors=authors,
            doi=doi
        ))
    # 2) Enrich with CrossRef if DOI present
    enriched: List[Paper] = []
    for p in papers:
        if p.doi:
            try:
                meta = await _get(f"{CROSSREF_BASE}{p.doi}")
                item = (meta or {}).get("message", {})
                if item.get("URL") and not p.url:
                    p.url = item.get("URL")
                if not p.year:
                    y = None
                    if "issued" in item and "date-parts" in item["issued"]:
                        y = item["issued"]["date-parts"][0][0]
                    p.year = y
            except Exception:
                pass
        enriched.append(p)
    return enriched

def attach_citation_keys(papers: List[Paper]) -> List[Paper]:
    for p in papers:
        p.citation_key = make_citation_key(p.title, p.authors, p.year)
    return papers
