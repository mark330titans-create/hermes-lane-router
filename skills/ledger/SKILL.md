---
name: ledger
description: Use on every substantive routed request. Log, update, search and list the request ledger.
version: 1.0.0
metadata:
  hermes:
    tags: [router, ledger]
---

# Ledger

CLI: `python3 ledger.py` (database path from `LEDGER_DB`).

## Per substantive message
1. After stating the route, log it **before** delegating: `ledger.py add "<owner's words verbatim>" --lane <lane>`. It prints `logged # N`.
2. After the lane answers: `ledger.py update N --status answered --result "<one-line conclusion>"`. Use `waiting-on-user` when a decision is pending, `parked` when deferred, `done` when finished.
3. Skip logging for small direct answers and greetings.

## Retrieval
- "What was that idea about X": `ledger.py search X` first.
- Open items: `ledger.py list --open`.
- Stale nags: `ledger.py list --stale-days 7`.

## Rules
- Write through the CLI, never a hand-written INSERT, because a wrong column name loses the row silently.
- Every argument is one line, because a newline inside a quoted argument breaks the wrapper shell.
- Keep the original text verbatim and never paraphrase it.
- Keep `--result` terse and non-sensitive. The ledger is shared with the router.
- Never delete rows. Correct with `update`.
- One idea that changes direction across turns stays one row. Update its result instead of adding a new row.
- A multi-lane item gets one row per lane, with each result cross-referencing the other.
