from typing import List, Optional
from ..models.schemas import Paper

def _first_author(authors) -> str:
    if not authors:
        return "Unknown"
    for a in authors:
        if a and a.name:
            return a.name.split()[-1]  # last name heuristic
    return "Unknown"

def make_citation_key(title: Optional[str], authors, year: Optional[int]) -> str:
    last = _first_author(authors)
    y = str(year) if year else "n.d."
    base = (last + y).replace(" ", "")
    # remove punctuation
    return "".join([c for c in base if c.isalnum() or c in "-_"])

def apa_reference(p: Paper) -> str:
    # Very simple APA-like reference
    author_str = "Unknown"
    if p.authors:
        names = []
        for a in p.authors:
            if a and a.name:
                parts = a.name.split()
                if len(parts) >= 2:
                    names.append(f"{parts[-1]}, {' '.join([n[0]+'.' for n in parts[:-1]])}")
                else:
                    names.append(a.name)
        if names:
            author_str = ", ".join(names)
    year = p.year or "n.d."
    title = p.title or "Untitled"
    url = p.url or (f"https://doi.org/{p.doi}" if p.doi else "")
    ref = f"{author_str} ({year}). {title}."
    if url:
        ref += f" {url}"
    return ref

def render_references_md(papers: List[Paper]) -> str:
    unique = []
    seen = set()
    for p in papers:
        entry = apa_reference(p)
        if entry not in seen:
            unique.append(entry)
            seen.add(entry)
    return "\n".join([f"- {e}" for e in unique])
