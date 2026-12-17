import json
from pathlib import Path

path = Path(__file__).with_name("session.json")


def save(match):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(match, indent=2), encoding="utf-8")
    temp.replace(path)


def load():
    if not path.exists():
        return None
    match = json.loads(path.read_text(encoding="utf-8"))
    states = ("Running", "Paused", "Expired", "Finished", "Completed")
    if not isinstance(match, dict) or match.get("status") not in states:
        raise ValueError("Invalid session in session.json")
    return match
