---
name: orchestrate
description: Use only when the user asks to orchestrate, delegate, fan out, parallelize or use subagents or workers. Never load it just because a task is large or has several parts.
---

Use this when a task splits cleanly across independent areas, or when combining fast high-headroom workers with a strong reviewer saves time and quota. Works in any harness. When m4code MCP tools are available, use `list_models`, the `delegate` family (`delegate`, `delegate_list`, `delegate_send`, `delegate_wait`, `delegate_stop`), `run_check` and `ask_user` as optional helpers. Without them, use your agent's native subagent, question and shell tools.

## Roles and model selection

1. Check enabled models, supported effort levels and remaining quota first (`list_models` when m4code is available, otherwise your agent's configured subagents). Pick by role and headroom, never by hardcoded brand.
2. **Lead (you):** own architecture, task decomposition, file boundaries, integration, final verification and commits. Workers never commit or push.
3. **Workers (fast, high-headroom tier):** fan out in parallel on well-bounded features, refactors, audits and review-fix rounds. For bounded read-only exploration, call `delegate` with `read_only: true` on a fast model, state the exact output format and length cap in the prompt, then wait with `delegate_wait`. For mechanical check loops, call `delegate` with `read_only: false` on a fast model and give it the failing command, diagnostics and affected files. On retries, reuse the same worker ID with `delegate_send` instead of starting a duplicate. Use `delegate_list` to see active workers and `delegate_stop` to cancel work you no longer need.
4. **Reviewer (strongest available tier from a different model family):** always pick a reviewer from a different model family than you and the workers whenever another strong family is enabled. Use `list_models` to pick a strong model from another family, call `delegate` with `read_only: true`, and wait with `delegate_wait`. Among the strong models that qualify, pick one whose quota pool has headroom in `list_models`, and use one that is low or ahead of pace only if no other qualifies. Without m4code, use a native cross-family reviewer or a cold read-only subagent on another strong family. Fall back to the strongest available cold reviewer only if no other family is configured, and note the limitation. Run one cold read-only review of the combined diff before landing anything touching cross-process state, protocols, permissions, concurrency or multiple subsystems. Fast workers write convincing first drafts that pass their own unit tests while hiding integration bugs. One strong cross-family review catches them.

For advice, a second opinion or breaking a loop, call `delegate` with `read_only: true` on a strong model, ideally from a different model family, then wait with `delegate_wait`. Among the strong models that qualify, pick one whose quota pool has headroom in `list_models`, and use one that is low or ahead of pace only if no other qualifies.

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
- "Do not commit or push; leave changes in the working tree."
- "Do not stop to ask about trivial choices such as branch, worktree or helper names. Pick a sensible default and note caveats in your report."

Wait with `delegate_wait` instead of polling `delegate_list` in a loop, and set `timeout_seconds` on long jobs. If a worker still pauses on a trivial choice, decline it with clear guidance (`decline_request_id` in `delegate_send` when available) and keep moving. Escalate only real product or irreversible decisions to the user through `ask_user` when available or your agent's question tool.

## Reviewer brief

Brief the reviewer with the repo path, base commit, goal, out-of-scope items and check results. On some agents, such as OpenCode and Antigravity, read-only reviewers cannot run shell commands like `git diff`, and prompts have length limits. Write the diff, or a changed-file summary plus the diff, to a temporary file inside the workspace or a scratch directory, or pass it cleanly when it fits. Tell the reviewer to read that file and inspect the codebase read-only. Delete the temporary file afterward. Treat a missing verdict or any uncovered file as an incomplete review, and rerun or cover the gap.

Ask for bugs, fragile hacks, reuse violations and security issues, each labeled `blocker`, `should` or `nit` with file:line. Fragile hacks and weakened security defaults are `blocker`; reuse violations are `should` or `blocker`, never `nit`.

## Closeout

1. Once all workers finish, check `git status` and `git diff --stat` to confirm clean boundaries and no stray files.
2. Run unified lint, import and type rules, and tests on a quiet machine (`run_check` when available, otherwise the repo's check commands).
3. Run one cold strong-model review of the combined diff using a different model family than the author whenever one is available. Pick the model with `list_models` as in the Reviewer role above, including its quota rule, call `delegate` with `read_only: true`, and wait with `delegate_wait`. Without m4code, use a native cross-family reviewer or a cold read-only subagent. Follow the reviewer brief above. Treat a missing verdict or uncovered file as an incomplete review.
4. Route real blockers and should-fix items back to the owning worker (or fix tiny issues yourself), re-verify the combined tree, and commit in clean logical groups.
