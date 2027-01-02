---
name: verify
description: Prove a code change really works and review diffs with third-party models. Load with work before the first edit of any code change (fix, feature, UI, removal, refactor), and for "verify", "prove it", "test it live", "screenshots", "review this", "second opinion", "have a model review it", or "look for bugs". Also builds and audits a repo's verify-* skill and feature map, and runs formal checks.
---

Tests can pass while the user still sees the problem. Try to prove yourself wrong. Test and verify your own work directly—do not spawn a separate verifier subagent to run or test the app for you.

1. **Before you edit,** write what you should see for each thing asked, and one case that must stay the same. For a refactor, compare old and new on the same inputs. For a bug, run a check that fails on the user's exact symptom, not on a build error or zero tests. Keep its output.
2. **Test what callers see:** results, errors and saved data. Take expected values from the request, never from the code under test.
3. **Adversarial checks:** test repeated actions (duplicate submits or imports), empty or malformed inputs, storage or persistence failures, and any user-facing docs or privacy pages the change affects.
4. **After the last edit,** run lint, types and the full tests once (if a PR follows, CI can be the full run). Build once after focused checks pass.
5. **Try to break risky changes.** This covers saved data, permissions, money, concurrency and parsers.
   - In a scratch copy, remove each rule you added, changed or moved, one at a time. A test must fail because of it. If none does, fix the test. Delete the scratch copy when done.
   - For concurrency, pause one caller while it waits, then resume. Do this once with the data changed by another caller, and once with only time run out. Check both results and what was saved. Then move the check to before the wait: a test must fail.
   - Run one round of **Independent review** below on the finished diff.
6. **Use the real app,** built from this checkout, on your own port and data folder. Batch multi-step browser checks into one script instead of dozens of tiny commands. Repeat the user's original steps, then check what else uses the code you changed, with existing data. If the repo has a `verify-*` skill, follow it.
7. **For UI, take screenshots and look at them.** Cover every layout and state you changed, including phone. For animation, capture a frame partway each way. Save them in a session-specific subfolder under your home directory so cleanup can remove the whole folder cleanly.

Say what you saw, what only tests covered and what you couldn't check. Track every scratch copy, temp folder and process tree you create (including child processes). Delete scratch copies and temp files as soon as their check finishes, and stop every process tree you started before reporting.

## Independent review

Run this in a **fresh context** with a third-party model so the author never signs off its own risky work. Run one round for risky changes here, or two rounds with two different models when the user asks for a review or during `ship` PR. The user's words override this.

1. **Pick a reviewer.** Use the model the user named, or respect any model roster in project rules — never silently substitute another model. Otherwise pick a strong model from a different family than the author (and the first reviewer, on round two) that isn't ahead of its usage pace. In OpenCode, search `opencode.models` and check `usage_limits`, then start the reviewer with `subagent` and its `model`, telling it to change nothing (prefer a read-only agent if one exists). If it edits files anyway, pick another, or allow it if the user named it.
2. **Send the brief below.** Paste the diff, because many reviewers can't run Git. Include new files. Don't share an earlier reviewer's findings.
3. **Run each finding.** Try its failing case against the real code in a scratch copy, then delete the copy. Drop what you disproved, and report what you couldn't settle. If the user only asked for a review, change nothing and report the real ones. Otherwise fix them, each with a test that fails without the fix.

An empty or off-topic reply isn't a review. Ask again with a narrower question, or report the gap.

> Goal: [the user's request]. Checks run: [results]. Diff: [diff]. Screenshots: [for UI].
>
> Find ways this fails that its tests would miss. Look for:
> - input that worked before and now breaks, repeated actions, empty/malformed inputs, lost errors or cancel paths
> - two calls overlapping: what changes while one waits for a lock? Is time, ownership or permission checked after the wait?
> - weakened security, or a rule each new route has to remember
> - code or rules the repo already has, fragile hacks, or code the goal doesn't need
> - for UI, a layout or state the screenshots don't show
>
> For each finding give `file:line`, a test or exact steps that would show it failing, the smallest fix, and `blocker`, `should` or `nit`. Finish with what you didn't check. Change nothing.

## Rare jobs

- Create or audit a repo's `verify-*` skill: `references/app-skill.md`
- Model or fuzz code that tests can't cover well: `references/formal.md`
