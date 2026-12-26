---
name: verify
description: Use for every code fix or behavior change, requests for proof, or to build or audit a repo verification skill and feature map, or formally check a high-risk invariant.
---

A green build is not proof. Drive the real app on the real user path, capture the action, resulting state and side effects, and keep proof artifacts intact across cleanup. Never weaken a journey, check or property to make it pass. When m4code MCP tools are available, prefer `run_check` for build, lint and test runs and `delegate` with `read_only: true` for parallel read-only feature-map audits. Without m4code, use your agent's shell and subagent tools.

## Verify a change

1. Before testing, list each requested outcome and the observable result that would disprove it. Include the exact affected case, a control and any state that must stay unchanged.
   When requirements interact, test a case where satisfying one could silently violate another. Exercise that combination through the public interface.
2. For bugs, observe the original symptom before the fix. Confirm the regression check ran and failed for that reason. A build error, zero matching tests or a timeout cannot establish the symptom. If you already edited, run the check against a scratch copy of the old code. Never undo user work.
3. For new or changed behavior, list the rules it adds or alters: filters, boundaries, order, ties, defaults, formats, refusals and what shows or links when. The risky ones are those where breakage is quiet or costly: parsers, branches, money, security, data writes and fixed bugs. Break each risky rule by hand and confirm a check notices. A cheap worker can run this loop in its own scratch copy and report caught or missed per rule.
   1. Work in a scratch copy outside the repo, never in the user's working tree. Run the check there first and confirm it passes unbroken.
   2. Remove one rule: drop the sort, the filter, the guard or the condition. Remove it rather than reverse it, because a reversed sort always fails while a missing one passes when the test data was already in order.
   3. Run the check and read why it failed. It is **caught** only if an assertion about that rule failed. A syntax, import or build error, a timeout or zero matching tests is a bad break, so redo it. If everything still passes, the rule is **missed**: strengthen the check and break the rule again.
   4. Restore the file from the original and confirm the check passes before the next rule, so one break never leaks into another.

   Start with the breaks you expect to slip through. Cover every risky rule, including those in pages and templates, where the check may be the built or running app rather than a unit test. Afterwards delete the scratch copy and confirm `git status` shows only the intended change. When you changed code that already had callers, run ordinary and edge inputs through the old and new versions and account for every difference.
4. After the last relevant edit, confirm the running artifact comes from the changed checkout. Repeat the same check and drive the original entry point. Compare protected state before and after. A fixture proves only the behavior exercised with that fixture.
5. Report each outcome as **passed**, **failed** or **unverified** with the action, expected and actual result, and a command or evidence link. Wait for checks to finish. Retry failures through safe alternatives. For remaining gaps state what you tried and the exact obstacle. Never claim the whole fix works while a required outcome failed or lacks evidence.

If the repo already has a project-local `verify-*` skill and feature map (under `.agents/skills/`, `.claude/skills/` or `.cursor/skills/`), read the map index and every feature file the change touches, run its doctor check, drive all listed entry points, capture evidence and run cleanup (confirming evidence survives). A proof that drives one convenient entry point is incomplete when the map lists others.

Other agents may be running the same app. Use a free port and your own scratch folder, confirm the process answering is yours, and stop it by its ID, never by name. If something unexpected answers, report what you saw and don't guess whose it is.

Without a project-local skill, prove directly on the real artifact: exercise the real user path (not internal setters or test-only endpoints), verify side effects (files written, rows inserted, network calls) alongside visible output, and verify what any dry-run or test mode actually skips rather than trusting its name. For UI, inspect a cropped screenshot or ARIA snapshot against what you expected, and use OS automation if computer-use tools are absent; unit or DOM tests do not replace live UI proof.

## Create a verification skill

Write a project-local verification skill for the next agent to read cold, mid-task.

1. **Interview the repo, not the user** (ask only what cannot be observed): Surface (web UI, CLI/TUI, desktop, API, mobile, library), Run (documented dev command, ports, env, seed data, auth), Drive (existing harnesses first: Playwright, PTY/tmux, curl, debug port, OS automation), Observe (screenshots, ARIA snapshots, transcripts, logs, exit codes, DB state) and Isolate (disposable data dir, port or profile; refuse to double-drive a shared instance). Fix or report broken startup before generating.
2. **Generate `verify-<app>/SKILL.md`** in the repo's existing skills directory (default `.agents/skills/verify-<app>/`) with YAML frontmatter (`name: verify-<app>` and a natural-language `description` naming the app, surface and when to use it) and six concrete sections with no placeholders:
   - **Launch**: exact start command from an empty disposable data dir (including migrations and seed data), real readiness check (usable, not just process up) and teardown. For short-lived CLIs or TUIs, build once and run each drive in its own isolated PTY.
   - **Doctor**: one read-only health check (process up, right build/version, port ours, auth valid) run before the first drive and after any failure.
   - **Drive**: harness recipe using stable handles (ARIA roles/names, data attributes, prompt strings, routes), never coordinates or tab order.
   - **Evidence**: artifact location and proof standards (real user path, action plus resulting state plus side effects, observed dry-run behavior).
   - **Cleanup**: kill only what you started (never by process name), wipe scratch state, and never delete proof artifacts.
   - **Helpers**: any shipped script must be executable with its exact invocation shown in `SKILL.md`.
3. **Seed the feature map**: create `verify-<app>/features/README.md` (baseline preconditions, driving conventions, proof/skip rules, feature links) plus one file per top 3 to 5 user-facing features with four H2s from the user's POV: `Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>` and `Gotchas`. Missing seed preconditions fail the journey and go in `Gotchas`.
4. **Prove before handoff**: run Launch, Doctor, drive one mapped feature, capture evidence, run Cleanup and confirm evidence still exists. Run Cleanup after failed iterations too. List any setup steps a stand-in environment performed that the real target will not.

## Maintain a verification skill

Edit only the verification skill directory (`SKILL.md`, `features/` and its harness scripts). Never edit product code during an audit.

1. **Locate**: find the repo's `verify-*` skill (if several exist, ask which one; if none exists, create one first).
2. **Index hygiene**: sync `features/README.md` with sibling files, fixing missing, extra, duplicate or dead entries.
3. **Source wave**: launch parallel read-only workers (one per feature file). Use `delegate` with `read_only: true` when m4code is available, otherwise native read-only subagents. Cap each report's length. Ask each worker to explain how its feature works from source, cite likely drift and return one concise live recipe. Sweep recent git churn for unmapped user-facing surfaces with concrete source paths.
4. **Live pass** (required even when source looks clean): the coordinator drives every feature serially following the skill's Launch model while holding three invariants: (a) run Doctor before the first drive, on each fresh session and after any failure (reset or relaunch on wedged UI); (b) verify evidence survives every cleanup; (c) clean failed-iteration residue so nothing outlives its drive. Mark an unreachable feature `verified-unreachable` only with its concrete prerequisite and attempted route (an omitted prerequisite is drift).
5. **Triage**: wrong or missing user-POV description is doc drift (fix the map); working behavior the harness cannot drive is a harness gap (fix and re-drive live); broken app behavior is a product regression (report it, never paper over it in docs).
6. **Outcome**: report `clean`, `changed` (proven verification updates only; re-read every changed file, and commit or open a PR only when told) or `blocked` (exact blocker).

## Formal check

Use for concurrency, retries, state machines, parsers, unsafe code or high-cost invariants that tests miss.

- Pick the lowest-cost tool that answers the question (TLA+ for ordering/concurrency models, a code-level verifier for memory, overflow or data invariants, or generated inputs against real code if no verifier fits the language).
- Tie every model step 1:1 to real repo code and names, state bounds and assumptions plainly, and prove each property can fail by running it against a broken variant of the code before reverting the break.
- Record covered files, functions, bounds and the sync commit in the project-local verify skill. When auditing after code changes, diff from the sync commit, update the model or harness from the code before rerunning, re-prove it can still fail, and report whether each failure is verification drift or a real code bug (with a plain-language counterexample and introducing commit).
