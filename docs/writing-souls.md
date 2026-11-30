# Writing a SOUL.md

`SOUL.md` is loaded every turn, so every line costs tokens on every request. I write it as a **contract**, not a biography.

## The sections I use

Names vary by lane, but each SOUL answers the same questions in this order:

1. **Mission.** One or two sentences. What this lane is for, and what it is not for.
2. **Source of truth.** Where the lane reads facts from. A path or a location, never a pasted copy.
3. **Operating rules.** The few behaviors that must hold on every turn (for example: verify before asserting, label confidence, draft before sending).
4. **Authority.** What the lane may do on its own.
5. **Boundaries (never).** The hard list: no external sends without approval, no edits to other lanes, no writes to shared stores from a private lane.
6. **Handoffs.** When to stop and return to the router or to me, and in what format.
7. **Tone.** A line or two. Short, direct, no filler.

Ops-style lanes add a **Truth pillars** section (the non-negotiables) and a **Scope guard** (what the lane must never execute). Planning lanes add the inventory they must ground ideas in.

## Rules that made SOULs better

- **Point at canon, don't copy it.** "Read `<path>` before answering" beats pasting the file. The SOUL stays small and the facts stay current.
- **State access honestly.** If a lane has no credentials yet, the SOUL says "none granted". A lane that believes it has access will invent results.
- **Write permission tiers, not vibes.** "May read the roster. May write the ledger. Never edit another lane's files." A tier a lane can recite is a tier I can test.
- **Separate planning from operating.** A planning lane must not execute. If it can both recommend and act, it will do both without asking.
- **Say what stays out when scope widens.** When I add duties to a lane, I write down what that lane still must not do.
- **Include the failure behavior.** "If a tool errors, say so. Do not substitute a guess." This one line prevents a lot of invented output.
- **Keep dated, volatile facts out.** A SOUL with this month's numbers is wrong next month. Put changing facts in a file it points to.

## Size

Router SOUL: about 12 KB at its largest. Lane SOULs: 2.5 to 7 KB. If a lane's SOUL passes about 8 KB, the extra is usually procedure that belongs in a skill.

## Test it with no tools

After writing a SOUL, I ask the lane two or three rule questions with tools turned off ("Without using tools: what are you allowed to send, and to whom?"). The answer should match the contract, and it should state its access honestly. If it doesn't, the SOUL is ambiguous, and I fix the file, not the question.

See [templates/lane-SOUL.template.md](../templates/lane-SOUL.template.md) and [examples/research-lane/SOUL.md](../examples/research-lane/SOUL.md).
