from schemas import ResearchResult, ReviewOutput
from utils import call_claude, parse_json_response

SYSTEM = """You are a research quality reviewer. Evaluate research results
for accuracy, coverage, and clarity. Return ONLY valid JSON:
{"quality_score": 8, "strengths": [...], "gaps": [...],
 "recommendation": "approve" or "revise"}"""

def review_research(
    query: str, results: list[ResearchResult]
) -> ReviewOutput:
    summary = "\n\n---\n\n".join(
        f"Q: {r.question}\nA: {r.answer}" for r in results
    )
    raw = call_claude(SYSTEM,
        f"Original query: {query}\n\nResearch:\n{summary}")
    return ReviewOutput(**parse_json_response(raw))
