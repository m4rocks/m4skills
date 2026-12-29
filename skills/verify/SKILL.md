---
name: verify
description: Prove a code change really works. Load with work before the first edit of any code change (fix, feature, UI, removal, refactor), and for "verify", "prove it", "test it live", "screenshots", or "look for bugs". Also builds and audits a repo's verify-* skill and feature map, and runs formal checks.
---

Tests can pass while the user still sees the problem. Try to prove yourself wrong.

1. **Before you edit,** write what you should see for each thing asked, and one case that must stay the same. For a refactor, compare old and new on the same inputs. For a bug, run a check that fails on the user's exact symptom, not on a build error or zero tests. Keep its output.
2. **Test what callers see:** results, errors and saved data. Take expected values from the request, never from the code under test.
3. **Adversarial checks:** test repeated actions (duplicate submits or imports), empty or malformed inputs, storage or persistence failures, and any user-facing docs or privacy pages the change affects.
4. **After the last edit,** run lint, types and the full tests once (if a PR follows, CI can be the full run). Build once after focused checks pass.
5. **Try to break risky changes.** This covers saved data, permissions, money, concurrency and parsers.
   - In a scratch copy, remove each rule you added, changed or moved, one at a time. A test must fail because of it. If none does, fix the test.
   - For concurrency, pause one caller while it waits, then resume. Do this once with the data changed by another caller, and once with only time run out. Check both results and what was saved. Then move the check to before the wait: a test must fail.
6. **Use the real app,** built from this checkout, on your own port and data folder. Batch multi-step browser checks into one script instead of dozens of tiny commands. Repeat the user's original steps, then check what else uses the code you changed, with existing data. If the repo has a `verify-*` skill, follow it.
7. **For UI, take screenshots and look at them.** Cover every layout and state you changed, including phone. For animation, capture a frame partway each way. Save them in a session folder under your home directory.
8. **Get fresh eyes** before you report or commit.

Say what you saw, what only tests covered and what you couldn't check. Stop only processes you started, by ID.

## Fresh eyes

Fresh eyes checks that you built what the user asked for. Start a new subagent on **your own model**. In m4code, use `delegate` with the model `list_models` marks `current`, without `read_only`, so it can run the app.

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
