# Memory vs skills

Both are markdown, and both shape answers, but they cost differently.

| | Memory (`MEMORY.md`, `USER.md`) | Skill (`SKILL.md`) |
|---|---|---|
| Loads | Every turn | Only when triggered |
| Size | Hard character budget (about 2,200 chars for notes) | As long as it needs to be |
| Holds | Facts true in every session | Procedures, pitfalls, task know-how |
| Phrasing | Declarative facts | Imperative steps |
| Goes stale | Slowly, but it still costs tokens | Only matters when used |

## Rules I follow

- **Memory is for what applies to every session**: who the user is, environment facts, standing conventions. Anything learned doing a task goes to that task's skill.
- **Write memory as facts, not instructions.** "User prefers short answers" is fine. "Always answer shortly" gets re-read as a directive and can override what the user is asking right now.
- **When memory is full, consolidate.** Replace stale entries instead of skipping the save.
- **If it would be stale within a week, it is not memory.** That belongs in session history.
- **A procedure is never memory.** If it has steps, it is a skill.
- **Private lanes keep private memory.** Nothing from a private lane is copied into shared stores or other lanes' context.

## Quick test

Ask: *"Would this be useful in a conversation that has nothing to do with the task that taught me?"* Yes means memory. No means a skill.
