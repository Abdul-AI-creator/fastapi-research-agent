from fastapi import APIRouter, HTTPException
from ..models.schemas import QueryIn, QuestionsOut, ResearchIn, ResearchOut, ReportIn, ReportOut, PipelineIn
from ..services import llm, retrieval, composer

router = APIRouter()

@router.post("/plan", response_model=QuestionsOut)
async def plan(data: QueryIn):
    qs = await llm.generate_questions(data.topic)
    return {"questions": qs}

@router.post("/retrieve", response_model=ResearchOut)
async def retrieve(data: ResearchIn):
    try:
        papers = await retrieval.get_research_papers(data.topic, limit=data.max_results)
        papers = retrieval.attach_citation_keys(papers)
        return {"papers": papers}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/report", response_model=ReportOut)
async def report(data: ReportIn):
    try:
        md = await composer.compose_report(topic=data.topic, papers=data.papers, pages=data.pages)
        return {"markdown": md}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/run", response_model=ReportOut)
async def run_pipeline(data: PipelineIn):
    try:
        papers = await retrieval.get_research_papers(data.topic, limit=data.max_results)
        papers = retrieval.attach_citation_keys(papers)
        md = await composer.compose_report(topic=data.topic, papers=papers, pages=data.pages)
        return {"markdown": md}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
