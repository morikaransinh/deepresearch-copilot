from schemas import SubQuestion
from utils import call_claude, parse_json_response

SYSTEM = """You are a research planner. Given a complex question,
break it into 3-5 focused sub-questions. Return ONLY valid JSON array:
[{"id": 1, "question": "...", "focus": "..."}]"""

def plan_research(query: str) -> list[SubQuestion]:
    raw = call_claude(SYSTEM, f"Research query: {query}")
    data = parse_json_response(raw)
    return [SubQuestion(**item) for item in data]