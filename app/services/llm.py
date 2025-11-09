import os
from typing import List
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

async def _openai_chat(messages, temperature=0.2):
    from openai import OpenAI
    client = OpenAI(api_key=OPENAI_API_KEY)
    resp = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=messages,
        temperature=temperature,
    )
    return resp.choices[0].message.content

async def generate_questions(topic: str) -> List[str]:
    prompt = (
        "You are an expert research planner. Given a research topic, "
        "ask 4–6 pointed clarification questions that reduce ambiguity and define scope."
        f"\nTopic: {topic}\nQuestions:"
    )
    if OPENAI_API_KEY:
        text = await _openai_chat([{"role":"user","content":prompt}], temperature=0.1)
        lines = [l.strip("- • ") for l in text.split("\n") if l.strip()]
        return [l for l in lines if len(l) > 3][:6]
    # Fallback mock
    return [
        "Which subdomain should we focus on (e.g., diagnostics, workflows, safety)?",
        "Target audience (academic, clinical, industry, policy)?",
        "Preferred timeframe or recency window?",
        "Geographic scope or datasets of interest?",
        "Any constraints (compute, ethics, regulation)?",
        "Preferred citation style (APA/MLA)?",
    ]

async def write_longform(topic: str, outline: str, context: str, words: int) -> str:
    prompt = f"""Write a comprehensive, coherent report.
- Topic: {topic}
- Target length: ~{words} words
- Use an academic tone, clear sections and transitions.
- Respect the outline strictly.
- Cite claims with in-text keys like (Smith2021) where relevant.
Outline:
{outline}

Context (summarized sources):
{context}
"""
    if OPENAI_API_KEY:
        return await _openai_chat([{"role":"user","content":prompt}], temperature=0.2)
    # Fallback mock
    return f"# {topic}\n\n{outline}\n\n{context[:1500]}\n\n(Generated draft; replace with real LLM when API key provided.)"
