---
name: review
description: Use for "review this", "second opinion", "have a model review it", "look for bugs", and the review step of full send and half send.
---

Run two rounds in sequence with two different models unless the user specifies otherwise. Give each reviewer the current diff and the original goal. Let the second reviewer form an independent opinion without seeing the first report.

## Pick a reviewer for each round

Check `list_models` before each round in m4code. Honor any model the user names. For the remaining slots:

1. Choose a capable model with healthy quota. Check remaining capacity and reset times across all reported windows. Avoid pools ahead of pace or close to a limit. Prefer the pool furthest behind its weekly pace, then the earliest reset.
2. Prefer a different family from the author and the other reviewer. The same model through another provider or at another effort still counts as the same model.
3. If you run out of eligible models, report which rounds you completed and why you stopped. Never count a repeated model as a second review.

In m4code, start the reviewer with `delegate`, `read_only: true` and high effort. If an agent refuses read-only (Mistral Vibe does), pick another, or if the user named it, start it without that flag and tell it to change nothing. Outside m4code, use your agent's read-only subagent. Keep working while it runs, and call `delegate_wait` only when nothing else is left.

## Brief it

For visible UI changes, give each reviewer the latest screenshots and any explicit user waiver. Ask them to identify affected layouts and states from the goal and diff, then check the screenshots against that list. Flag missing, outdated or inaccessible evidence as a `blocker` against the relevant UI line unless the user waived that check. Name the missing view even when the code looks correct and tests pass.

Some read-only reviewers can't run `git diff`, so write the diff to a temp file in the workspace and delete it afterward. Send the repo path, base commit, goal, what is out of scope, check results and the path to the diff. Then ask for:

- **Bugs**: input that worked before and now fails, missed cancel or error paths, races, catches that drop the reason.
- **Security**: weakened defaults, unsafe casts, unparsed input, and rules a new route has to remember to call or that leave out methods, content types or uncaught errors.
- **Duplication**: code or rules the repo, framework or a dependency already has, even when worded differently, and blocks copied within the diff.
- **Shape**: changes that bypass a shared interface, one member of a growing family hard-coded into its host, one-off features made abstract, and stored state or types that can drift.
- **Tests** that stay green when the rule they name is removed.
- **Fragile hacks.**

Each finding needs `file:line` and a label: `blocker`, `should` or `nit`. Hacks and weakened security are always `blocker`. Duplication is at least `should`.

## After each round

If the verdict is missing or a file was skipped, follow up with that reviewer. Check findings against the code. For a review-only request, leave the files unchanged and combine the verified findings into one report.

When fixes are in scope, make the smallest justified changes and verify them before moving on. Refresh the diff for round two so it includes the fixes. Stop after the second round unless the user asks for more.
