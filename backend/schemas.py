from pydantic import BaseModel
from typing import Optional, Literal
from datetime import datetime

class ResearchRequest(BaseModel):
    query: str
    max_sub_questions: int = 4

class SubQuestion(BaseModel):
    id: int
    question: str
    focus: str  # e.g. "risks", "statistics", "examples"

class ResearchResult(BaseModel):
    sub_question_id: int
    question: str
    answer: str
    sources: list[str]

class ReviewOutput(BaseModel):
    quality_score: int  # 1-10
    strengths: list[str]
    gaps: list[str]
    recommendation: Literal["approve", "revise"]

class ResearchSession(BaseModel):
    session_id: str
    query: str
    status: Literal["planned", "researched", "reviewed", "done"]
    sub_questions: list[SubQuestion] = []
    research_results: list[ResearchResult] = []
    review: Optional[ReviewOutput] = None
    created_at: datetime = datetime.now()
