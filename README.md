# Competition Clock and Scoring System

I built this Python console project for **my personal 10 m shooting practice**. I wanted a straightforward way to record the score of each shot, keep track of practice sessions, and save a report afterwards without interrupting score entry.

## Features

- Practice, Sprint, Standard, and custom session formats.
- Set the duration in minutes, number of shots, and maximum score per shot.
- Enter one score at a time; the program asks for the next shot automatically.
- Track time quietly instead of showing a constantly updating countdown.
- Display **Time Over!** once, after the next input when the limit has been reached.
- Continue recording scores after time expires.
- Pause and resume sessions where the selected format allows it.
- Recover an unfinished session and generate a text report with its event history.

## Run

Use Python 3.8 or newer; no third-party packages are needed. Keep the project Python files together.

```bash
python3 main.py
```

Choose a session format, enter a custom duration in **minutes** if needed, and press Enter to start. Type the score for each shot and press Enter. Type `finish` to stop early. In formats that permit it, use `pause` and `resume`.

## Scoring and reports

The current version accepts **whole-number scores only**, from 0 up to the limit set for the session. It does **not** support decimal scores such as 9.8 or 10.2.

Sessions are stored locally in `session.json` for recovery. Completed sessions produce a text report with the shot totals and event history. The report name includes its date, time, and a four-digit number, for example:

```text
Report_18-12-2026_01-12-48_1260.txt
```

Time is checked after an entry, so it does not interrupt typing; the notification can appear later than the exact expiry time. This is a personal practice tracker, not an official electronic scoring system.

## Tests

```bash
python3 -m unittest
```

Built as a practical Python project with AI assistance.
