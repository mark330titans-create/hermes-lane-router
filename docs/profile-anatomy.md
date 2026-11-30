# Profile anatomy

A Hermes profile lives in its own directory. This is the part I touch, trimmed to what matters for a lane:

```
profiles/<lane>/
├── config.yaml        # model block, delegation, plugins (no secrets in the repo)
├── SOUL.md            # the lane's contract, loaded every turn
├── memories/
│   ├── MEMORY.md      # lane facts, entries separated by a § line, size-capped
│   └── USER.md        # who the lane is working for
├── skills/
│   ├── <skill>/SKILL.md
│   └── .archive/      # skills pruned from this lane, kept not deleted
├── cron/jobs.json     # this lane's scheduled jobs
└── state.db           # this lane's own session history (SQLite)
```

## Why separate directories matter

- **Isolation by default.** A lane's memory and sessions are its own. The router sees answers, not files.
- **Per-lane cost control.** Each profile has its own model block. A lookup lane can run a cheaper model than the router.
- **Per-lane schedules.** A lane's nightly job belongs to the lane, so when I retire a lane its jobs go with it.
- **Diffable behavior.** If a lane starts acting differently, I check what changed in `SOUL.md` and `skills/` instead of guessing.

## One gateway for all profiles

I run **one** gateway process that serves every profile, not one gateway per profile. Per-profile gateway services multiplied memory use and process count quickly. A new profile is picked up automatically, so creating a lane does not mean installing another service.

## Shared truth lives outside the profiles

Facts that more than one lane needs (a policy file, an inventory, a knowledge base) live in a shared location that lanes read. A `SOUL.md` **points at** those files instead of copying them. Copies drift, and a lane that quotes a stale copy sounds confident while being wrong.
