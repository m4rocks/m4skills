---
name: review
description: Use for "review this", "second opinion", "have a model review it", "look for bugs", and the review step of full send and half send.
---

For a review request, full send or half send, run two rounds in sequence with two different models unless the user specifies otherwise. Let the second reviewer form an independent opinion without seeing the first report. For the focused check in `work`, use one read-only advisor at medium effort when available. Skip round two for that check.

## Pick a reviewer for each round

Check `list_models` before each round in m4code. Honor any model the user names. For the remaining slots:

1. Choose a capable model with healthy quota. Check remaining capacity and reset times across all reported windows. Avoid pools ahead of pace or close to a limit. Prefer the pool furthest behind its weekly pace, then the earliest reset.
2. Prefer a different family from the author and the other reviewer. The same model through another provider or at another effort still counts as the same model.
3. If you run out of eligible models, report which rounds you completed and why you stopped. Never count a repeated model as a second review.

In m4code, start the reviewer with `delegate`, `read_only: true` and high effort for formal rounds. If an agent refuses read-only (Mistral Vibe does), pick another, or if the user named it, start it without that flag and tell it to change nothing. Outside m4code, use your agent's read-only subagent. Keep working while it runs, and call `delegate_wait` only when nothing else is left.

## Brief it

For visible UI changes, give each reviewer the latest screenshots and any explicit user waiver. Ask them to identify affected layouts and states from the goal and diff, then check the screenshots against that list. Flag missing, outdated or inaccessible evidence as a `blocker` against the relevant UI line unless the user waived that check. Name the missing view even when the code looks correct and tests pass.

Send the original goal, scope, base commit, check results and current changes, including staged edits and the contents of new files. Many read-only reviewers can't run Git, so put the diff in the first message or give the path to a temporary copy in the workspace. Delete the copy afterward. For a large change, focus on the affected production paths and identify any omissions.

For a focused check, ask for a concrete failure that could pass the current tests and the smallest fix. Separate required fixes from optional simplifications. If code was removed or replaced, check which behavior it preserved. If operations can overlap, trace two calls through the reads, writes and returned results. What can change while a call waits or after it releases a lock? Can it return another caller's result? Check for:

- **Bugs**: input that worked before and now fails, missed cancel or error paths, races, catches that drop the reason.
- **Security**: weakened defaults, unsafe casts, unparsed input, and rules a new route has to remember to call or that leave out methods, content types or uncaught errors.
- **Duplication**: code or rules the repo, framework or a dependency already has, even when worded differently, and blocks copied within the diff.
- **Shape**: changes that bypass a shared interface, one member of a growing family hard-coded into its host, one-off features made abstract, and stored state or types that can drift.
- **Tests** that stay green when the rule they name is removed.
- **Fragile hacks.**

Each finding needs `file:line` and a label: `blocker`, `should` or `nit`. Hacks and weakened security are always `blocker`. Duplication is at least `should`.

## After each round

Ask what the reviewer checked, what they skipped and their verdict. An empty, unrelated or timed-out reply leaves the scope unreviewed. Narrow the question to the missing paths or report the gap. Check each finding against the code. For a review-only request, leave the files unchanged and combine the verified findings into one report.

When fixes are in scope, fix confirmed defects with the smallest change and one focused regression check per distinct failure. Take optional advice only when it simplifies the result. Verify the fixes. For a formal review, refresh the diff for round two. Stop after the second round unless the user asks for more.
