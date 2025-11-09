from pydantic import BaseModel, Field
from typing import List, Optional

class QueryIn(BaseModel):
    topic: str = Field(..., example="AI in Medical Imaging")

class QuestionsOut(BaseModel):
    questions: List[str]

class ResearchIn(BaseModel):
    topic: str
    answers: Optional[List[str]] = None
    max_results: int = 8

class Author(BaseModel):
    name: str

class Paper(BaseModel):
    title: str
    year: Optional[int] = None
    url: Optional[str] = None
    abstract: Optional[str] = None
    authors: Optional[List[Author]] = None
    doi: Optional[str] = None
    citation_key: Optional[str] = None  # e.g., "Smith2021"

class ResearchOut(BaseModel):
    papers: List[Paper]

class ReportIn(BaseModel):
    topic: str
    papers: List[Paper]
    pages: int = 10  # 5-15

class ReportOut(BaseModel):
    markdown: str

class PipelineIn(BaseModel):
    topic: str
    pages: int = 10
    max_results: int = 8

class ExportPdfIn(BaseModel):
    markdown: str
