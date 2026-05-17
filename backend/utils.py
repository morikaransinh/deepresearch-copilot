import anthropic, os, json
from tavily import TavilyClient
from dotenv import load_dotenv
load_dotenv()

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
tavily = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])

def call_claude(system: str, user: str) -> str:
    msg = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1500,
        messages=[{"role": "user", "content": user}],
        system=system,
    )
    return msg.content[0].text

def search_web(query: str, max_results: int = 4) -> list[dict]:
    results = tavily.search(query=query, max_results=max_results)
    return results.get("results", [])

def parse_json_response(text: str) -> dict | list:
    # Strip markdown code fences if Claude wraps the JSON
    text = text.strip().removeprefix("```json").removesuffix("```").strip()
    return json.loads(text)