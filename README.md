# NetBird Founders Strategic Projects Tracker

Synthetic learning project. This repository uses synthetic demo data only and was built for learning and portfolio practice. It is not production software and contains no real company, customer, candidate or employee data.

## Purpose

Tracks founders office strategic projects across growth, product and operations with owners, milestones, risks and decisions needing escalation.

## Features

- Scores initiative health from milestone progress, overdue work, risk level and decision age
- Flags blocked projects and stale decisions so founders see only items needing attention
- Summarises portfolio status by team and priority for a weekly leadership review
- Ranks escalation items by impact and delay so urgent decisions surface first

## How to run

```bash
python3 main.py
```

## How to test

```bash
python3 -m unittest test_main.py -v
```

## Architecture

```mermaid
flowchart LR
    A[Strategic project record] --> B[Health scoring]
    B --> C[Escalation ranking]
    C --> D[Founders review brief]
```

Records stay as plain dictionaries and lists. Calculations are rule based and deterministic, scoring is separated from reporting, and sorted output keeps every review repeatable.

## Files

- `main.py` contains the deterministic standard library implementation and demo.
- `test_main.py` contains unit tests for the core logic.
- `ARCHITECTURE.md` explains design choices, data flow and limitations.
- `config.json` holds the small set of review thresholds and settings.

## Limitations

- Demo data is small, so results show logic rather than real operating performance.
- Excel and Sheets remain the review surface for an operations team, this code supports clean inputs and checks.
- A real deployment would need access control, audit history, backups and owner approval.
