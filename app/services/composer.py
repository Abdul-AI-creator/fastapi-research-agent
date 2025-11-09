from typing import List
from . import citations, llm
from ..models.schemas import Paper

OUTLINE = [
    "Introduction",
    "Clarified Scope and Definitions",
    "Literature Review",
    "Methodology",
    "Findings",
    "Discussion",
    "Limitations",
    "Future Work",
    "Conclusion"
]

def _build_outline_md() -> str:
    return "\n".join([f"- {h}" for h in OUTLINE])

def _context_from_papers(papers: List[Paper]) -> str:
    blocks = []
    for p in papers:
        auth = ", ".join([a.name for a in (p.authors or [])]) or "Unknown"
        key = p.citation_key or citations.make_citation_key(p.title, p.authors, p.year)
        blocks.append(f"[{key}] {p.title} ({p.year}) — {auth}\n{(p.abstract or '')[:700]}")
    return "\n\n".join(blocks)

def _target_words(pages: int) -> int:
    pages = max(5, min(15, pages))
    return pages * 350

async def compose_report(topic: str, papers: List[Paper], pages: int = 10) -> str:
    words = _target_words(pages)
    outline = _build_outline_md()
    context = _context_from_papers(papers)
    body = await llm.write_longform(topic=topic, outline=outline, context=context, words=words)
    refs = citations.render_references_md(papers)
    md = f"# {topic}\n\n{body}\n\n## References\n\n{refs}\n"
    return md
