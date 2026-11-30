# Delegating to a lane

The router hands work to a lane with the Hermes CLI in one-shot mode:

```bash
hermes -p <lane> chat -q "<brief>"
# long briefs:
hermes -p <lane> chat -Q --query-file brief.md > out.txt 2>&1
```

Check the real flags with `hermes -p <lane> chat -h` before scripting a dispatch. Don't invent flags.

## Writing the brief

A lane starts with no memory of the conversation, so the brief carries everything:

- The user's words verbatim, so intent isn't paraphrased away.
- Facts already verified, labeled "recon done, do not repeat", so the lane spends its budget reasoning.
- **Which existing files to read or supersede.** Inventory what already exists before specifying work, or the lane re-derives it.
- **Off-limits areas** and anything it must not start (paid steps, production changes).
- What to return: findings, costs, and decisions the user still owes.

Template: [templates/brief.template.md](../templates/brief.template.md).

## Checking what comes back

A lane's report is a claim, not a fact.

- **Spot-check the headline claim** with an independent read (a status code, a file hash, a `git log`) before reporting it as done.
- **Keep the lane's confidence labels.** If it said "from memory", verify against a primary source before removing the label.
- **A one-shot that finishes in seconds with no tool calls did not look anything up.** It answered from notes. Put the live facts in the brief or verify afterward.
- **Don't truncate the lane's output** with `head` or `tail`. The cut lands on the answer. Save to a file and read the file.
- **A non-zero exit from the dispatch wrapper doesn't mean the lane failed.** It's the last command's exit code. Check the output file and the lane's session store before declaring it failed.
- **Re-measure counts** a lane reports, using the definition the decision needs.

## Failure handling

- **Rate limit at dispatch:** the lane consumed nothing. Don't poll. Tell the user the lane is down until the reset and offer a direct, lower-confidence answer.
- **Rate limit mid-run:** read the partial output, then resend only the unfinished part, stating what is already done.
- **Corrections while a one-shot runs** can't reach it, because a background chat has no stdin. Let it finish, then send a short follow-up naming what was delivered and what changed.
- **Bulk web lookups** (dozens of searches) saturate a lane's search quota. Script them and give the lane only the editing work.
- **Long jobs:** run in the background with a notification on exit, and read the lane's final block when it lands instead of polling.

## Approval gates for writes

A lane that can change an external system gets access last, after a smoke test. Writes go through a **gate**: classify the call by tier, print an impact preview, require a single-use, time-limited approval bound to the exact command, snapshot first, and log every step. The gate is a software control on a trusted host, not a security boundary, and the SOUL says so and lists the verbs the classifier cannot see.
