---
name: work
description: Load first for any task in a code repo, before reading or editing. Covers fix, build, change, refactor, tidy, debug, test, investigate ("any idea why", "look into"), explain, version bump, tag and release. Also for "go auto", "full auto" or when the user says they are stepping away.
---

The current code is the truth. Old plans, notes and comments are claims to check.

**Team requests.** Load `orchestrate` whenever asked to swarm, delegate or use workers, even mid-task. Otherwise keep implementation solo. Advisor and verification rules still apply.

**Only a question or an investigation?** Edit nothing. Follow one real case to the first place it goes wrong. Answer with the cause, your proof and the fix you'd make.

## Every code change

Put these steps in your task list. Close each one with what you ran and saw, or with `blocked` and why. "Small" and "follows a pattern" are not reasons to skip a step.

1. **Say what was asked:** `Asked: <what the user will see when it's done>`. If their words could mean something else that changes the work, add `Could also mean:`.
2. **See the problem.** Run `git status` and leave changes you didn't make alone. For a bug, reproduce the user's exact symptom, not one near it. If it won't reproduce, add logging and test competing causes.
3. **Trace the code** through its callers, saved data and outside interfaces. Find the first wrong decision, and the closest existing code to reuse.
4. **Ask an advisor** if a case below applies. Otherwise write `advisor: not needed`.
5. **Choose the simplest correct fix.** First check whether existing behavior, configuration or deleting redundant code solves it. Then reuse existing code before adding anything new. Fix the cause. Keep each rule in one place. Remove what it replaces, but keep what other users of the code rely on. Finish an edit batch and run focused checks before running a slow full build.
6. **Read your whole diff.** Remove anything the request doesn't need.
7. **Prove it** with the `verify` skill. If you edit again, redo the checks that edit affects.
8. **Report** in about 100 words: what works now, screenshots for UI, one line of proof, then decisions and anything you couldn't check.

## Execution habits

- **Wait once, don't spin:** for a slow build or test run, use one blocking wait with a generous timeout rather than polling or sleeping in a loop.
- **Keep fixes lean:** for small, low-risk fixes, skip optional advice and review. Honor explicit team requests.
- **Shared data:** once you hold the lock that protects the write, read the time, owner and permission again. Return the row you wrote, not a later read.
- **Every way out:** trace success, error, cancel and retry. Each must release what it holds, and running it twice must be safe.
- **Hidden causes:** a guard, retry or swallowed error that hides a bad state is not a fix. Stop the bad state from being created.
- **Outside data:** check it once, where it enters.

## Ask an advisor

Ask when any of these is true, even if you feel sure:

- Another reading of the request would change the work, or the user has corrected you.
- You can't reproduce their problem.
- Two fixes have failed. First write down what both assumed, and run a check that could prove it wrong.
- The change touches saved data, permissions, money, concurrency or anything hard to undo.

An advisor is a read-only subagent, at least as strong as you. Respect any model roster the user or project rules set; never silently substitute another model. In OpenCode, pick a model from `opencode.models` that isn't ahead of its usage pace (`usage_limits`), and start it with `subagent`, using a read-only agent if one exists or otherwise telling it to change nothing.

- **About meaning,** send the user's exact messages and what the app does today. Ask what they want to see and what else they could mean. Leave out your own reading. Still unclear? Ask the user.
- **About a plan,** send the goal, files, approach and how you'll prove it. Ask what must stay true, how it could fail, and what's simpler.

Its answer is a lead, not proof. If you are a subagent, ask your parent instead. If you can't start one, say so in the report.

## Limits

- Commit or push only when told, using `ship`.
- Ask before you add a dependency, delete data, widen the request or do something hard to undo. Decide the rest yourself and keep going until it's done.
- Never weaken a test, check or security rule to get past it. No fragile hacks.
- If the user is wrong about something or heading for a dead end, say so and offer the better option.
- Stay in the current checkout unless they ask for a worktree.

**"Go auto" or "I'm leaving":** ask nothing. Take the option you'd recommend and list those choices at the end. It never adds permission to publish, spend or delete.

**Release, tag or version bump:** follow `references/release.md`.
