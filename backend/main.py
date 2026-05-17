from fastapi import FastAPI, HTTPException
from schemas import *
from planner import plan_research
from researcher import research_question
from reviewer import review_research
import uuid

app = FastAPI(title="DeepResearch Copilot")
sessions: dict[str, ResearchSession] = {}

@app.post("/research/plan")
def create_plan(req: ResearchRequest):
    sid = str(uuid.uuid4())[:8]
    sub_qs = plan_research(req.query)
    sessions[sid] = ResearchSession(
        session_id=sid, query=req.query,
        status="planned", sub_questions=sub_qs)
    return sessions[sid]

@app.post("/research/{session_id}/execute")
def execute_research(session_id: str):
    s = sessions.get(session_id)
    if not s: raise HTTPException(404, "Session not found")
    s.research_results = [
        research_question(q) for q in s.sub_questions]
    s.status = "researched"
    return s

@app.post("/research/{session_id}/review")
def review_session(session_id: str):
    s = sessions.get(session_id)
    if not s: raise HTTPException(404, "Session not found")
    s.review = review_research(s.query, s.research_results)
    s.status = "reviewed"
    return s