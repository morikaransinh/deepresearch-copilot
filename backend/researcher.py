from schemas import SubQuestion, ResearchResult
from utils import call_claude, search_web

SYSTEM = """You are a research analyst. Given a question and web search
results, write a clear 2-3 paragraph answer using only the provided sources.
End with a bullet list of source URLs used."""

def research_question(sq: SubQuestion) -> ResearchResult:
    results = search_web(sq.question)
    context = "\n\n".join(
        f"[{r['url']}]\n{r['content']}" for r in results
    )
    answer = call_claude(SYSTEM,
        f"Question: {sq.question}\n\nSources:\n{context}")
    sources = [r["url"] for r in results]
    return ResearchResult(
        sub_question_id=sq.id,
        question=sq.question,
        answer=answer,
        sources=sources
    )