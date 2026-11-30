# Lessons (failure modes and the rule each produced)

| What went wrong | Rule |
|---|---|
| A lane stated a hardware spec or version from notes and was wrong | Check live facts (a health endpoint, a read-only command) before they enter a brief or a report |
| A lane answered in 30 seconds with no tool calls | That's memory, not research. Put live facts in the brief or verify afterward |
| A guessed address answered HTTP 200, but the service was a different one | Identify a service by its content (title, a service-specific endpoint), not by an open port |
| An ADR still described hardware that had been swapped | Plans and ADRs are dated drafts. Check the inventory and report the mismatch as a correction |
| A planning lane started acting on its plans | Separate planning from operating in the SOUL, and enforce it with access |
| "Approve X" came before X's prerequisites were done | Record the approval, hold execution, and report what is unmet |
| Truncating a lane's output cut off the answer | Capture to a file and read the file |
| A per-profile gateway service multiplied processes and memory | One gateway serves all profiles |
| A new profile failed with an unknown-provider error | A new profile needs its model block and provider plugin wired explicitly |
| A SOUL grew to 12 KB | Procedure belongs in skills, which load only when needed |
| A skill turned into an incident log | Write one imperative rule with its reason, patch lines in place, no narrative |
| The router commented on everything | Narrow interjection rule: conflict, deadline or cost, or reversal only |
| A private lane's content ended up in a shared store | Answer-only reporting plus explicit walls in the SOUL |
| An agent sent or published something unapproved | Draft first. Nothing leaves the system without the owner's approval |

## The standing principles

- **Diagnose before acting.** Look at the real state before any fix.
- **Confidence labels** on anything unverified.
- **Draft first** for anything external.
- **Treat agent output as a draft.** I check it against a source before relying on it.
- **Disagree out loud.** If the router disagrees with a lane, it says so separately and never edits the lane's conclusion silently.
