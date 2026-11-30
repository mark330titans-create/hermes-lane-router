# hermes-lane-router

How I run [Hermes Agent](https://hermes-agent.nousresearch.com/docs) as a **router plus specialist lanes**, and how I write the files that decide how each lane behaves.

I use one Hermes profile as a chief of staff (the **router**) and more than ten other profiles as **lanes** (research, ops, planning, a private career lane, and so on). Every request goes to the lane that has the right skills and memory, and every request is logged. This repo documents the pattern and gives you the templates and the one tool I wrote for it (a dependency-free ledger).

It is a write-up of a personal setup, not a framework and not a product. I built it with AI coding assistance, and I maintain it by reading, testing and correcting what the agents produce.

## The idea in one screen

```
you -> router profile --classify--> lane profile (own SOUL, skills, memory, cron)
            |                              |
            |<-------- answer only --------+
            v
        ledger.db  (one row per request: lane, status, result)
```

A Hermes **profile** is an isolated agent: its own config, `SOUL.md`, `skills/`, `memories/`, `cron/` and session database. That isolation is what makes lanes useful. A lane can't read another lane's memory, and its behavior is set by files I can open, diff and version.

## What decides how a lane answers

Four kinds of markdown file, in order of how often they load:

| File | Loads | Job |
|---|---|---|
| `SOUL.md` | every turn | Identity, scope, hard boundaries, tone. The contract. |
| `memories/MEMORY.md`, `USER.md` | every turn | A few durable facts. Hard size budget. |
| `skills/<name>/SKILL.md` | only when its trigger matches | How to do one kind of task, including the pitfalls learned doing it. |
| `skills/<name>/references/*.md` | only when the skill pulls it in | Depth that would bloat the skill. |

The rule that organizes all of it: **always-loaded files stay small, task knowledge lives in skills.** See [docs/writing-souls.md](docs/writing-souls.md), [docs/writing-skills.md](docs/writing-skills.md) and [docs/memory-vs-skills.md](docs/memory-vs-skills.md).

## Contents

| Path | What it is |
|---|---|
| [docs/profile-anatomy.md](docs/profile-anatomy.md) | What is on disk for one profile |
| [docs/writing-souls.md](docs/writing-souls.md) | How I structure `SOUL.md`, with the sections I use |
| [docs/writing-skills.md](docs/writing-skills.md) | How I write `SKILL.md` so it loads at the right time |
| [docs/memory-vs-skills.md](docs/memory-vs-skills.md) | What goes in memory vs a skill |
| [docs/routing-loop.md](docs/routing-loop.md) | The router's classify, delegate, report, log loop |
| [docs/delegation.md](docs/delegation.md) | Handing work to a lane through the CLI, and checking what comes back |
| [docs/building-a-lane.md](docs/building-a-lane.md) | My build order for a new lane |
| [docs/lessons.md](docs/lessons.md) | Failure modes I hit and the rule each produced |
| [templates/](templates) | Starting files: router SOUL, lane SOUL, skill, memory, brief |
| [examples/research-lane/](examples/research-lane) | A small working-shaped lane: SOUL plus one skill |
| [skills/ledger/](skills/ledger) | The skill that tells the router how to use the ledger |
| [ledger.py](ledger.py) | The ledger CLI (Python standard library only) |

## Try the ledger

```bash
export LEDGER_DB=./ledger.db
python3 ledger.py add "Compare two home-server backup options" --lane ops
python3 ledger.py update 1 --status answered --result "Option B, restore tested"
python3 ledger.py list --open
python3 ledger.py list --stale-days 7
python3 ledger.py search backup
```

Python 3.8+. No installs.

## What this is not

- Not tested by anyone but me, on one person's workload, over months. Treat the numbers and rules as one data point.
- Not a replacement for Hermes docs. Install and config questions go to the official documentation.
- Not a guarantee of correct answers. Lanes can be wrong, so the design assumes review (see [docs/lessons.md](docs/lessons.md)).

## License

MIT. See `LICENSE`.
