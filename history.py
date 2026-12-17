from datetime import datetime
from pathlib import Path
import random


def add(match, now, text):
    stamp = datetime.fromtimestamp(now).isoformat(timespec="seconds")
    match["events"].append(f"{stamp}  {text}")


def report(match):
    scores = match["scores"]
    count = match["count"]
    limit = match["limit"]

    lines = [
        f'{match["name"]} | {match["status"]}',
        f'Duration: {match["duration"] // 60} min | Score range: 0-{limit}',
        f'Pause allowed: {"yes" if match["pause"] else "no"}',
        f'Active time: {int(match["elapsed"])} seconds',
        f"Bullets recorded: {len(scores)}/{count}",
        f"Total score: {sum(scores)}/{count * limit}",
        "",
        "Event history",
        *match["events"]
    ]

    date = datetime.now().strftime("%d-%m-%Y_%H-%M-%S")
    num = random.randint(1000, 9999)
    name = f"Report_{date}_{num}.txt"
    path = Path(__file__).parent / name

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("\n".join(lines[:6]))
    print("Report:", name)
