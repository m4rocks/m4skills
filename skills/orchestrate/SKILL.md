---
name: orchestrate
description: Use when the user asks for subagents, workers, parallel work, "delegate" or "orchestrate", or gives the work to a named model ("use deepseeks for this", "dispatch sonnet", "have neon build it"). If the named model should only review, use review. Never load it just because a task is large.
---

You lead: you own the design, the split, integration, the final checks and every commit. Workers do bounded pieces and never commit or push.

In m4code use `list_models`, `delegate`, `delegate_send`, `delegate_list`, `delegate_stop` and `run_check`. Otherwise use your agent's own subagents and shell.

## Pick models

- Use the models the user named, and keep to any limit they set on count, effort or usage.
- Otherwise, among models good enough for the job, take the quota pool furthest behind its weekly pace, soonest reset first, because unused quota expires. Avoid pools that are low, nearly full on the short window or ahead of pace. Check again before each batch.
- Use low effort for scouting and mechanical fixes, medium for bounded features, and high for design, review and stuck problems.
- Do it yourself when writing the brief would take longer than the job.

## Split

- Give each parallel worker its own files, and tell it which files the others own.
- Build shared pieces before you fan out, so workers don't each write their own.
- Run full suites and anything on a shared port one at a time. Workers run only the checks for their slice.

## Brief

A worker starts cold. Give it:

- the goal and why it matters, and the exact files it owns
- the existing code to reuse or follow, and the constraints
- the observable result that proves it's done, and the check to run
- what to send back, with a length cap

Tell it to change nothing else, not to commit, to choose names and other small details itself, and to say what it didn't verify. Start scouts and reviewers with `read_only: true`.

## Run

- Keep working while workers run. Call `delegate_wait` only when nothing else is left, and don't poll `delegate_list`.
- If a worker stops on a small question, answer it with `delegate_send` (pass `decline_request_id` for a pending request). Take only product or irreversible decisions to the user.
- For follow-ups, reuse the worker that knows the area. Send back the smallest failing input, the expected and actual result, and what must keep working.
- After two failed repairs, or when its quota runs low, stop the worker. Fix it yourself or brief a stronger model with what was learned.
- Treat reports as claims. Read the diff and rerun the key check yourself.

## Land

1. When every worker is done, check `git status` for stray or overlapping edits.
2. Run lint, types and the full test suite once on the combined result, and use the app as the user would.
3. Get one review of the combined diff with the `review` skill, from a family that didn't write it. Send real findings back to the owning worker, or fix small ones yourself.
4. Commit in logical groups only if the user told you to.
