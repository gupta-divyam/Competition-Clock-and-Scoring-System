from history import add


def start(settings, now):
    match = dict(settings)
    match.update(start=now, updated=now, elapsed=0, status="Running",
                 scores=[], events=[])
    add(match, now, "Match started")
    return match


def check(match, now):
    if match["status"] != "Running":
        return []

    old = match["elapsed"]
    duration = match["duration"]
    elapsed = old + max(0, now - match["updated"])
    match["updated"] = max(now, match["updated"])
    match["elapsed"] = min(elapsed, duration)
    messages = []
    if elapsed >= duration:
        match["status"] = "Expired"
        add(match, now - (elapsed - duration), "Time expired")
        messages.append("Time Over!")
    return messages


def enter(match, value, now):
    messages = check(match, now)
    state = match["status"]
    if state not in ("Running", "Paused", "Expired"):
        return messages

    value = value.strip().lower()
    if value == "finish":
        match["status"] = "Finished"
        text = "Match ended early."
    elif value in ("pause", "resume") and state == "Expired":
        return messages + ["Time is already over."]
    elif value in ("pause", "resume") and not match["pause"]:
        return messages + ["Pauses are disabled for this format."]
    elif state == "Paused":
        if value != "resume":
            return messages + ["Match paused. Type resume or finish."]
        match["status"] = "Running"
        match["updated"] = now
        text = "Match resumed."
    elif value == "pause":
        match["status"] = "Paused"
        text = "Match paused."
    else:
        limit = match["limit"]
        if not value.isdecimal() or len(value) > 5 or int(value) > limit:
            return messages + [f"Enter a whole score from 0 to {limit}."]
        scores = match["scores"]
        scores.append(int(value))
        text = f'Shot {len(scores)}/{match["count"]}: {scores[-1]}'
        if len(scores) == match["count"]:
            match["status"] = "Completed"

    add(match, now, text)
    if match["status"] == "Completed":
        add(match, now, "All scores recorded")
    return messages + [text]
