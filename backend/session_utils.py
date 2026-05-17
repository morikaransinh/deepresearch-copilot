import json, os
from pathlib import Path
from schemas import ResearchSession

SESSIONS_DIR = Path("../sessions")
SESSIONS_DIR.mkdir(exist_ok=True)

def save_session(session: ResearchSession) -> None:
    path = SESSIONS_DIR / f"{session.session_id}.json"
    with open(path, "w") as f:
        # model_dump_json returns a string — write it directly
        f.write(session.model_dump_json(indent=2))

def load_session(session_id: str) -> ResearchSession | None:
    path = SESSIONS_DIR / f"{session_id}.json"
    if not path.exists():
        return None
    with open(path) as f:
        return ResearchSession.model_validate_json(f.read())
def list_sessions() -> list[dict]:
    """Return all saved sessions as a summary list."""
    sessions = []
    for path in sorted(SESSIONS_DIR.glob("*.json"), reverse=True):
        try:
            with open(path) as f:
                data = json.load(f)
            # Make sure data is a dict, not a string
            if not isinstance(data, dict):
                continue
            sessions.append({
                "session_id": data.get("session_id", ""),
                "query":      data.get("query", ""),
                "status":     data.get("status", ""),
                "created_at": data.get("created_at", ""),
                "score":      data.get("review", {}).get("quality_score")
                              if isinstance(data.get("review"), dict)
                              else None
            })
        except Exception:
            pass  # skip corrupted files
    return sessions

def delete_session(session_id: str) -> bool:
    """Delete a session file. Returns True if deleted."""
    path = SESSIONS_DIR / f"{session_id}.json"
    if path.exists():
        path.unlink()
        return True
    return False
