---
name: verify
description: Prove a code change really works. Load with work before the first edit of any code change (fix, feature, UI, removal, refactor), and for "verify", "prove it", "test it live" or "screenshots". Also builds and audits a repo's verify-* skill and feature map, and runs formal checks.
---

Passing tests cover only what they check. Could the user still see the original problem while every assertion passes? Use the real app the way the user would and inspect the result. Judge the design separately from the test results.

## Verify a change

1. **Say what would prove you wrong.** For each thing asked, name the result you should see. Include the exact case the user reported and one that must stay the same. If two requirements interact, test them together.
2. **For a bug, see it fail first.** The check must fail for the reported reason, not because of a build error, a timeout or zero matching tests. If you already edited, run it on a scratch copy of the old code.
3. **Keep test runs narrow while you work.** Run only the tests your change touches. Run the full suite once, after the last edit. If a PR follows, CI is the full run. Never rerun a green check on unchanged code.
4. **When existing callers are affected**, run the same ordinary and edge inputs through the old and new versions. Check what removed lines guaranteed, including defaults, argument order and existing data. Every difference must be one the user asked for.
   For concurrent writes, use independent callers. Pause one at a boundary where its assumptions can expire, let the other make progress, then resume. Check both return values and the stored result.
5. **Check review coverage.** Apply "Focused diff check" in `work` even when finishing an existing patch. Record the reviewer, the paths reviewed and any gaps. A plan review or a self-check cannot establish independent coverage.
6. **Use the real thing after the last edit.** Confirm the running app is built from your checkout, then follow the user's path and check the side effects: files, rows, requests. If the repo has a `verify-*` skill (in `.agents/skills/`, `.claude/skills/` or `.cursor/skills/`), follow it and drive every entry point its feature map lists for this change. Update the map if a path changed.
7. **For UI, take screenshots.** Inspect each affected layout and state, including desktop and phone when both change. Save the evidence outside the checkout in a session folder under your home directory. Move any captures made inside the repo there before removing scratch files. Include them in the PR when applicable and embed them in your reply unless `ship` has run session cleanup.
8. **For motion, inspect the transition itself.** Capture a frame partway through each direction. For browser animations, pause and seek to a known point. If a capture shows only the settled view, retake it. Check normal playback and reduced motion separately. An active animation alone doesn't prove the effect is visible.
9. **Get fresh eyes.** When your own checks pass, follow the section below before you report, commit or push.

If one way of checking fails, try another before you call something unverified. Then say what you tried and what stopped you. Distinguish what you saw from what tests established or you inferred from code. A test on fake data or a stand-in proves only that case, so say when you used one.

Use your own port and scratch folder. Track every temporary output path, including copies outside the repository. Keep evidence for review until full send or wrap up, then follow "Session cleanup" in `ship`. Check that the process answering is yours, and stop it by its ID, never by name. In m4code, `run_check` keeps build, lint and test output short.

### Fresh eyes

You may have built the wrong thing well. Have a new subagent on your own model use the result and judge it against the user's words. This is separate from `review`, which looks for bugs in the code.

Do it for every fix, feature or change the user can see or run, including command output and API responses. Skip it only when nothing they can see or run changed, and name what you compared to know that. If you're a delegated worker, skip it and tell your parent, who runs it once on the combined result.

In m4code, `list_models` marks your model as `current`. Start the verifier with `delegate` on that model and leave out `read_only`, which would stop it running the app. If you can't start a subagent, say so in the report.

Send it:

- every message the user wrote about this task, word for word and in order, with their screenshots
- how to start and use the app from this checkout, with its own port and data folder
- which layouts exist, such as desktop and phone
- the rules below

Leave out your diff, your explanation, your test results and your reading of the request. They would pass your misunderstanding on. Tell it to:

1. Write what the user should see for each thing they asked, before opening the app or the code.
2. Use the app as the user would, starting with the exact case they described. Take screenshots of visible results and look at them.
3. Mark each thing asked `met`, `not met` or `couldn't check`, with what it saw. A related improvement doesn't make the original request `met`.
4. List anything that looks wrong, feels unfinished or wasn't asked for.
5. Change nothing in the checkout, start no other agents, and stop what it started.

Compare `git status --short` and `git diff HEAD` before and after, because nothing stops it editing. Check each finding yourself. Fix the real ones, then send the same verifier only those to recheck, at most twice. If you disagree about what the user meant, follow "Settle what the user means" in `work`. Put anything left as `not met` or `couldn't check` in the report.

### Break the costly rules

Do this only for money, security, data writes and parsers. In a scratch copy outside the repo, remove one rule at a time (drop the guard, filter or sort, don't reverse it) and run its check. It is caught only if an assertion about that rule fails. If everything still passes, strengthen the check and try again. Restore the file before the next rule, and delete the copy at the end.

## Create a verification skill

Write it for an agent that opens it cold, in the middle of a task.

1. Learn from the repo how to run the app (command, ports, seed data, sign-in), drive it (Playwright, PTY, curl, OS automation), observe it (screenshots, logs, database) and isolate it (throwaway data folder, port or profile). Ask only what you can't find out. Fix or report broken startup first.
2. Write `verify-<app>/SKILL.md` in the repo's skills folder (default `.agents/skills/`). Its description names the app and when to use it. Give it these sections, with no placeholders:
   - **Launch**: the exact command from an empty data folder, a check that the app is usable, and teardown.
   - **Doctor**: one read-only check that the process, version, port and sign-in are right. Run it before the first drive and after any failure.
   - **Drive**: stable handles such as roles, names, data attributes and routes, never coordinates.
   - **Evidence**: where proof is saved and what counts as proof.
   - **Cleanup**: stop only what you started. Keep evidence until `ship` runs session cleanup.
   - **Helpers**: each shipped script with its exact command.
3. Write `features/README.md` (setup, conventions, links) and one file for each of the top 3 to 5 features, with the headings `Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>` and `Gotchas`.
4. Prove it: launch, doctor, drive one feature, save evidence, stop the app and confirm the evidence is available for review.

## Audit a verification skill

Edit only the verification skill's folder, never product code.

1. Match `features/README.md` to the files beside it.
2. Read the source behind each feature file, with parallel read-only workers if you have them, and list what drifted. Check recent commits for features the map lacks.
3. Drive every feature live, one at a time, even if the source looks fine. Mark one unreachable only with the missing prerequisite and the route you tried.
4. Fix wrong descriptions and harness gaps. Report broken app behavior as a bug, and don't hide it in the docs.
5. Report `clean`, `changed` or `blocked` with the exact blocker.

## Formal check

Use it for concurrency, retries, state machines, parsers and unsafe code that tests can't cover well.

- Pick the cheapest tool that answers the question: TLA+ for ordering, a code verifier for memory and data rules, or generated inputs against the real code.
- Tie each step of the model to real code, state its bounds, and show that each property fails on a broken variant.
- Record the files, bounds and commit in the repo's verify skill. After code changes, update the model first, then rerun it. Say whether a failure is a stale model or a real bug.
