# Writing skills

A skill is a markdown file that teaches a lane how to do one kind of task. Unlike `SOUL.md`, it loads only when it is relevant, so a lane can hold dozens of skills without paying for them on every turn. My lanes carry between about 12 and 75 skills each.

## Format

```markdown
---
name: source-check
description: Use when a claim needs a source. Verify against the primary source before reporting.
version: 1.0.0
metadata:
  hermes:
    tags: [research, verification]
---

# Source check

(procedure, pitfalls, examples)
```

## The description is the trigger

The agent decides whether to load a skill from the **name and description alone**, so the description is the most important line in the file.

- Start with **"Use when <situation>."** The trigger comes first, then one line on what the skill does.
- Keep the first ~57 characters a self-contained trigger. Some listings truncate there.
- Write the situation as the user would encounter it ("Use when a host is fully down"), not as a feature name.
- If two skills could both match, the descriptions are too vague. Sharpen the trigger or merge them.

## Body structure

1. **One-sentence purpose.**
2. **Procedure.** Numbered steps, in the order I'd do them.
3. **Rules / pitfalls.** The things that went wrong when I did it before, each as a short imperative with the reason ("Verify against the service's own health endpoint, because a notes file can be months stale").
4. **References.** Longer material moves to `references/<topic>.md` and the skill links to it.

## Write lessons, not logs

The biggest quality jump in my skills came from one editing rule: **each pitfall is one imperative rule plus its reason, with no incident narrative.** "Don't pipe a lane's output through `tail`; the truncation lands on the answer" is reusable. "On Tuesday the output got cut off" is not.

Also:
- **One rule per bullet.** If a bullet has "and also", split it.
- **No dates, ticket numbers or names in the rule.** They age and add noise.
- **Patch, don't pile on.** When a skill was missing a step or had a wrong command, I fix that line in place instead of appending a new section. A skill that only grows becomes a log.
- **Name real commands and real paths.** A skill that says "check the logs" is worse than one that says which log and what a bad line looks like.

## Where skills come from

- **After a hard task**, I record what I learned in the skill I used, or write a new one if none fits.
- **When a lane misbehaves**, the fix is a skill edit, and the next run tests it.
- **Specialist roles become skills, not extra profiles.** One profile with several skills shares one memory and one audit trail. I split into a new profile only when memory, privacy or schedules need to differ.

## Pruning

A new profile starts with a large bundled skill set. I move the irrelevant ones into `skills/.archive/` instead of deleting them, then add only what the lane needs. Fewer skills means cleaner trigger matching.

See [templates/SKILL.template.md](../templates/SKILL.template.md) and [examples/research-lane/skills/source-check/SKILL.md](../examples/research-lane/skills/source-check/SKILL.md).
