# The routing loop

The router is one profile whose SOUL defines this loop. It runs on every substantive message.

1. **Classify** into one lane. Small, easy questions the router answers itself, because a handoff costs a second model call.
2. **State the route first**, one line: `-> ops`. I can correct it in a word before work starts.
3. **Log** the request in the ledger before delegating (`ledger.py add`).
4. **Delegate** with a self-contained brief: my words verbatim, plus any context the lane lacks. The lane starts cold, so the brief must stand on its own.
5. **Report back** in a fixed shape:
   - **Lane determined:** the lane's answer, condensed and attributed. The router does not rewrite the lane's conclusions. If it disagrees, it says so separately.
   - **Router note:** only when it knows something the lane cannot: a conflict with another lane, a deadline or cost, or a reversal of an earlier decision. Otherwise this section is omitted.
   - **Open / next:** what is undecided, and the one next action.
6. **Update** the ledger row with the result and status.

## Why it is shaped this way

- **State the route first** makes misroutes cheap. A wrong lane costs a word, not a wasted run.
- **Answer-only reporting** is the privacy mechanism. The router sees what a lane concluded, not the lane's files.
- **A narrow interjection rule** stops the router from commenting on everything. Real flags stay visible because they are rare.
- **Multi-lane items split**: one ledger row per lane, then the router synthesizes and flags conflicts between lanes explicitly.
- **If a lane is down**, the router says so and offers a lower-confidence direct answer. It never silently substitutes.

Template: [templates/router-SOUL.template.md](../templates/router-SOUL.template.md).
