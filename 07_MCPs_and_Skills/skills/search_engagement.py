"""
Skill: search_engagement
Searches the MWFG engagement factsheet for relevant information.
"""
from pathlib import Path

SKILL_META = {
    "name": "search_engagement",
    "description": "Search the MWFG engagement factsheet for relevant information about workstreams, budget, risks, team, or milestones.",
    "version": "1.0.0",
    "parameters": {
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "Keywords or question to search for"},
        },
        "required": ["query"],
    },
}

_FACTSHEET_PATH = Path(__file__).parent.parent.parent / "01_Demo_Day" / "data" / "accenture_factsheet.md"


def run(query: str) -> str:
    if not _FACTSHEET_PATH.exists():
        return "Factsheet not found."
    lines = _FACTSHEET_PATH.read_text().splitlines()
    terms = query.lower().split()
    results = []
    for i, line in enumerate(lines):
        if any(t in line.lower() for t in terms):
            start = max(0, i - 1)
            end = min(len(lines), i + 3)
            results.append("\n".join(lines[start:end]))
    return "\n---\n".join(results[:5]) if results else "No matching content found."
