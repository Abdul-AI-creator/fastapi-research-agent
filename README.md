# FastAPI Research Agent — Exact Spec Version

Implements a **research agent** per the job spec:

- User enters a **topic**
- Agent generates **intelligent clarification questions**
- Retrieves **relevant literature online**
- Generates a **structured 5–15 page report** with **consistent references & in‑text citations**
- Modular FastAPI backend, scalable & maintainable

## Features
- **LLM Integration**: OpenAI (optional). If `OPENAI_API_KEY` is not set, a deterministic mock is used so you can demo locally.
- **Retrieval**: Semantic Scholar (no key) + Crossref DOI metadata. Optional Tavily (`TAVILY_API_KEY`) for general web search.
- **Citations**: APA-style references via internal formatter; in‑text citations auto-inserted like `(Author, Year)`.
- **Length Control**: `pages` parameter (default 10) targets ~350 words/page.
- **Endpoints** (modular) and an all‑in‑one pipeline:
  - `POST /agent/plan` → clarification questions
  - `POST /agent/retrieve` → literature list
  - `POST /agent/report` → report from selected papers
  - `POST /agent/run` → end‑to‑end (topic → report)
  - `POST /export/pdf` → export Markdown → PDF

## Quickstart
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    # macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # (fill keys if you have them)
uvicorn app.main:app --reload
# Open http://127.0.0.1:8000/docs
```

## Environment
```
OPENAI_API_KEY=
OPENAI_MODEL=gpt-4o-mini
TAVILY_API_KEY=
```

## Structure
```
app/
  main.py
  models/schemas.py
  routes/agent.py
  routes/export.py
  services/llm.py
  services/retrieval.py
  services/citations.py
  services/composer.py
  utils/pdf_generator.py
```

## Notes
- This code is portfolio-ready, readable, and modular. Swap any component (LLM, search) in `services/` without touching routes.
- For production, add auth (API keys/JWT), logging, persistent DB, and better PDF styling.
