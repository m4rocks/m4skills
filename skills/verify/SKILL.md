---
name: verify
description: Prove a code change really works and review diffs for bugs. Load with work before the first edit of any code change (fix, feature, UI, removal, refactor), and for "verify", "prove it", "test it live", "screenshots", "review this", "second opinion", "have a model review it", or "look for bugs". Also builds and audits a repo's verify-* skill and feature map, and runs formal checks.
---

Tests can pass while the user still sees the problem. Try to prove yourself wrong.

1. **Before you edit,** write what you should see for each thing asked, and one case that must stay the same. For a refactor, compare old and new on the same inputs. For a bug, run a check that fails on the user's exact symptom, not on a build error or zero tests. Keep its output.
2. **Test what callers see:** results, errors and saved data. Take expected values from the request, never from the code under test.
3. **Adversarial checks:** test repeated actions (duplicate submits or imports), empty or malformed inputs, storage or persistence failures, and any user-facing docs or privacy pages the change affects.
4. **After the last edit,** run lint, types and the full tests once (if a PR follows, CI can be the full run). Build once after focused checks pass.
5. **Try to break risky changes.** This covers saved data, permissions, money, concurrency and parsers.
   - In a scratch copy, remove each rule you added, changed or moved, one at a time. A test must fail because of it. If none does, fix the test.
   - For concurrency, pause one caller while it waits, then resume. Do this once with the data changed by another caller, and once with only time run out. Check both results and what was saved. Then move the check to before the wait: a test must fail.
   - Run one round of **Independent review** below on the finished diff.
6. **Use the real app,** built from this checkout, on your own port and data folder. Batch multi-step browser checks into one script instead of dozens of tiny commands. Repeat the user's original steps, then check what else uses the code you changed, with existing data. If the repo has a `verify-*` skill, follow it.
7. **For UI, take screenshots and look at them.** Cover every layout and state you changed, including phone. For animation, capture a frame partway each way. Save them in a session folder under your home directory.
8. **Get fresh eyes** before you report or commit.

Say what you saw, what only tests covered and what you couldn't check. Stop only processes you started, by ID.

## Independent review

Run this in a **fresh context** so the author never signs off its own risky work. Run one round for risky changes here, or two rounds with two different models when the user asks for a review or during `ship` PR. The user's words override this.

1. **Pick a reviewer.** Use the model the user named, or respect any model roster in project rules — never silently substitute another model. Otherwise pick a capable model from a different family than the author (and the first reviewer, on round two) that isn't ahead of its usage pace. In m4code, use `list_models`, then `delegate` with `read_only: true`. If an agent refuses read-only, pick another, or drop the flag if the user named it.
2. **Send the brief below.** Paste the diff, because many reviewers can't run Git. Include new files. Don't share an earlier reviewer's findings.
3. **Run each finding.** Try its failing case against the real code in a scratch copy. Drop what you disproved, and report what you couldn't settle. If the user only asked for a review, change nothing and report the real ones. Otherwise fix them, each with a test that fails without the fix.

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

## Fresh eyes

Independent review looks for bugs in the diff. Fresh eyes checks that you built what the user asked for. Start a new subagent on **your own model**. In m4code, use `delegate` with the model `list_models` marks `current`, without `read_only`, so it can run the app.

Skip it only when nothing the user can see or run could change, and say what you compared. If you are a subagent, leave it to your parent.

Send only this. Your diff, explanation and test results would pass on your mistakes:

> Check whether this app does what the user asked. Their messages, word for word: [all of them, with screenshots]
> Start it with: [command, port, data folder]. Layouts: [desktop, phone].
> 1. Before opening anything, write what the user should see for each thing they asked.
> 2. Use the app as they would, starting with the case they described. Look at your screenshots.
> 3. Mark each thing `met`, `not met` or `couldn't check`, and say what you saw.
> 4. List anything that looks wrong or that they didn't ask for.
> Don't edit files or start other agents. Stop what you started.

Check that it left your files alone. Fix the real problems, then have it recheck them, twice at most in total. Report whatever is left.

## Rare jobs

- Create or audit a repo's `verify-*` skill: `references/app-skill.md`
- Model or fuzz code that tests can't cover well: `references/formal.md`
