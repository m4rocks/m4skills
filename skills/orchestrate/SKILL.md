---
name: orchestrate
description: Use only when the user asks to orchestrate, delegate, fan out, parallelize or use subagents or workers. Never load it just because a task is large or has several parts.
---

Use this when a task splits cleanly across independent areas, or when combining fast high-headroom workers with a strong reviewer saves time and quota. Works in any harness. When m4code MCP tools are available, use `list_models`, the `delegate` family (`delegate`, `delegate_list`, `delegate_send`, `delegate_wait`, `delegate_stop`), `run_check` and `ask_user` as optional helpers. Without them, use your agent's native subagent, question and shell tools.

## Roles and model selection

1. Check enabled models, supported effort levels and remaining quota first (`list_models` when m4code is available, otherwise your agent's configured subagents). Pick by role and quota, never by hardcoded brand. Among the models good enough for a role, prefer the quota pool furthest behind pace on its weekly or longer window, soonest reset first, because unused quota expires. Use a pool that is low, nearly full on its short window or ahead of pace only if no other model qualifies. Limits can differ between models in one agent. Read them from `list_models` with m4code, otherwise from whatever usage your agent shows. Recheck before each new batch or retry.
   Where effort is adjustable, use low for scouting and mechanical fixes, medium for well-bounded implementation and high or above for design, review and stuck loops.
   Each worker starts cold, so do a job yourself when briefing it would take longer. Run only as many workers at once as the pools can carry, spread across pools.
2. **Lead (you):** own architecture, task decomposition, file boundaries, integration, final verification and commits. Workers never commit or push.
3. **Workers (fast, high-headroom tier):** fan out in parallel on well-bounded features, refactors, audits and review-fix rounds. For bounded read-only exploration, call `delegate` with `read_only: true` on a fast model, state the exact output format and length cap in the prompt. For mechanical check loops, call `delegate` with `read_only: false` on a fast model and give it the failing command, diagnostics and affected files. On retries, reuse the same worker ID with `delegate_send` instead of starting a duplicate, unless its quota pool has run low. Then stop it and brief a worker in another pool with the failure and the changes so far. Use `delegate_list` to see active workers and `delegate_stop` to cancel work you no longer need.
4. **Reviewer (strongest available tier from a different model family):** always pick a reviewer from a different model family than you and the workers whenever another strong family is enabled. Use `list_models` to pick a strong model from another family, call `delegate` with `read_only: true`. Without m4code, use a native cross-family reviewer or a cold read-only subagent on another strong family. Fall back to the strongest available cold reviewer only if no other family is configured, and note the limitation. Run one cold read-only review of the combined diff before landing anything touching cross-process state, protocols, permissions, concurrency or multiple subsystems. Fast workers write convincing first drafts that pass their own unit tests while hiding integration bugs. One strong cross-family review catches them.

For advice, a second opinion or breaking a loop, call `delegate` with `read_only: true` on a strong model, ideally from a different model family. Call `delegate_wait` only when nothing else can happen without the report. Otherwise keep working, or end the turn if the task allows it, and the report arrives as a message.

## Slicing and boundaries

- Give every parallel worker strictly disjoint file paths, and list the paths sibling workers own so each worker ignores sibling edits in `git status` and never collides.
- Reuse an idle worker for follow-ups in the same area (`delegate_send` when available, or your agent's resume tool) instead of starting a duplicate.
- When returning failed work to a worker, give the smallest reproducing input, expected result, actual result and relevant constraint. Preserve passing behavior. After the repair, rerun the failing case and the surrounding regression suite.
- Keep heavy full-suite runs and shared-port browser tests serial. Workers run narrow lint and tests on their own slice, and you run the unified suite once all workers finish.

## Worker briefs

Every worker brief must state:
- Exact outcomes and constraints.
- Owned paths and sibling-owned paths not to touch.
- Narrow verification commands to run before reporting back.
- A report format and length cap.
- "Do not commit or push; leave changes in the working tree."
- "Do not stop to ask about trivial choices such as branch, worktree or helper names. Pick a sensible default and note caveats in your report."

Never poll `delegate_list` in a loop. A `delegate_wait` timeout leaves the worker running. If a worker still pauses on a trivial choice, decline it with clear guidance (`decline_request_id` in `delegate_send` when available) and keep moving. Escalate only real product or irreversible decisions to the user through `ask_user` when available or your agent's question tool.

## Reviewer brief

Brief the reviewer with the repo path, base commit, goal, out-of-scope items and check results. On some agents, such as OpenCode and Antigravity, read-only reviewers cannot run shell commands like `git diff`, and prompts have length limits. Write the diff, or a changed-file summary plus the diff, to a temporary file inside the workspace or a scratch directory, or pass it cleanly when it fits. Tell the reviewer to read that file and inspect the codebase read-only. Delete the temporary file afterward. Treat a missing verdict or any uncovered file as an incomplete review, and rerun or cover the gap.

Ask for bugs, fragile hacks, reuse violations and security issues, each labeled `blocker`, `should` or `nit` with file:line. Fragile hacks and weakened security defaults are `blocker`; reuse violations are `should` or `blocker`, never `nit`.

## Closeout

1. Once all workers finish, check `git status` and `git diff --stat` to confirm clean boundaries and no stray files.
2. Run unified lint, import and type rules, and tests on a quiet machine (`run_check` when available, otherwise the repo's check commands).
3. Run one cold strong-model review of the combined diff using a different model family than the author whenever one is available. Pick the model with `list_models` by the quota rule above and call `delegate` with `read_only: true`. Without m4code, use a native cross-family reviewer or a cold read-only subagent. Follow the reviewer brief above. Treat a missing verdict or uncovered file as an incomplete review.
4. Route real blockers and should-fix items back to the owning worker (or fix tiny issues yourself), re-verify the combined tree, and commit in clean logical groups.
