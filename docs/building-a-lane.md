# Building a lane

Fixed order: **design, approval, profile, SOUL and skills, smoke test, access last.**

1. **Read before designing.** Look at the lanes that overlap. Specialist roles become **skills inside one profile**, not new profiles, unless memory, privacy or schedules must differ.
2. **Write the plan** to a file and get approval before building.
3. **Create the profile**: `hermes profile create <name> --description "..."`.
4. **Wire the model.** A new profile gets the generic default, not the parent's. Set the `model:` block explicitly and confirm a test chat runs.
5. **Prune skills** to the lane's job (about 15 is a good target). Move extras to `skills/.archive/`.
6. **Write the SOUL**: point at canon, state permission tiers and boundaries, and state actual access ("none granted" until verified). Seed `MEMORY.md` and `USER.md` with lane-only facts.
7. **Smoke test with no tools**: two or three rule questions. Confirm it states its access honestly.
8. **Log the build** in the ledger.
9. **Grant access last**, with explicit approval and a gate for anything that writes.

## Checks I run before calling it done

- A fresh chat, because a running session's skill list is fixed at start.
- Stale routing layers the new lane replaces (old dispatch rules, "escalate to X" text) are listed for retirement.
- Never edit another lane's SOUL, skills, memory or schedule. Copy from it read-only.
- Never install a separate gateway service for the profile. The shared gateway already serves it.

## Retiring or folding a lane

Export first, delete never until the user says. Inventory what the old lane owns (schedules that really exist, rooms, skills). Move behavior into the new lane's SOUL, re-create real scheduled jobs under it, pause the old ones so nothing runs twice, and leave a pointer to the export.
