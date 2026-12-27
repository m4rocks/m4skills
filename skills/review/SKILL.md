---
name: review
description: Get a code review from another model. Use for "review this", "second opinion", "sol loop", "have neon / opus / sonnet look at it" or "look for bugs", and for the review step of full send and half send.
---

Run one round with one strong reviewer that starts cold. More rounds only if the user asks.

## Pick the reviewer

1. If the user named a model, use it.
2. Otherwise pick a strong model from a different family than the one that wrote the code. Among those, take the quota pool furthest behind its weekly pace, and avoid pools that are low, nearly full on the short window or ahead of pace.
3. If no other family is available, use the strongest model you have and say so.

In m4code, `list_models` shows models and quota. Start the reviewer with `delegate`, `read_only: true` and high effort. If an agent refuses read-only (Mistral Vibe does), pick another, or if the user named it, start it without that flag and tell it to change nothing. Outside m4code, use your agent's read-only subagent. Keep working while it runs, and call `delegate_wait` only when nothing else is left.

## Brief it

Some read-only reviewers can't run `git diff`, so write the diff to a temp file in the workspace and delete it afterward. Send the repo path, base commit, goal, what is out of scope, check results and the path to the diff. Then ask for:

- **Bugs**: input that worked before and now fails, missed cancel or error paths, races, catches that drop the reason.
- **Security**: weakened defaults, unsafe casts, unparsed input, and rules a new route has to remember to call or that leave out methods, content types or uncaught errors.
- **Duplication**: code or rules the repo, framework or a dependency already has, even when worded differently, and blocks copied within the diff.
- **Shape**: changes that bypass a shared interface, one member of a growing family hard-coded into its host, one-off features made abstract, and stored state or types that can drift.
- **Tests** that stay green when the rule they name is removed.
- **Fragile hacks.**

Each finding needs `file:line` and a label: `blocker`, `should` or `nit`. Hacks and weakened security are always `blocker`. Duplication is at least `should`.

## Act on it

If the verdict is missing or a file wasn't covered, get that part reviewed. Check each finding against the code. Fix the real ones with the smallest change, answer the wrong ones with evidence, and list extras as follow-ups. If the user asked only for a review, report the findings and don't edit.
