---
name: verify
description: Use for every code fix or behavior change, requests for proof, or to build or audit a repo verification skill and feature map, or formally check a high-risk invariant.
---

A green build is not proof. Drive the real app on the real user path, capture the action, resulting state and side effects, and keep proof artifacts intact across cleanup. Never weaken a journey, check or property to make it pass.

## Verify a change

1. Before testing, list each requested outcome and the observable result that would disprove it. Include the exact affected case, a control and any state that must stay unchanged.
2. For bugs, observe the original symptom before the fix. Confirm the regression check ran and failed for that reason. A build error, zero matching tests or a timeout cannot establish the symptom. If you already edited, run the check against a scratch copy of the old code. Never undo user work.
3. For new behavior, break each rule and confirm a check notices. `scripts/break_check.py`, next to this file, does it in a scratch copy and leaves the working tree alone:

   ```bash
   python3 <this skill>/scripts/break_check.py --test "npm test" <<'JSON'
   [{"rule": "due today is not late", "file": "src/late.ts", "old": "days > 0", "new": "days >= 0"}]
   JSON
   ```

   Give it one entry per rule, and remove the rule rather than reverse it. `MISSED` means the tests cannot see that rule. Read the reason beside each `CAUGHT`: a syntax or import error is a bad break, not a catch. When you changed code that already had callers, run ordinary and edge inputs through the old and new versions and account for every difference.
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
3. **Source wave**: launch parallel read-only subagents (one per feature file) to explain how each feature works from source, cite likely drift and return one concise live recipe. Sweep recent git churn for unmapped user-facing surfaces with concrete source paths.
4. **Live pass** (required even when source looks clean): the coordinator drives every feature serially following the skill's Launch model while holding three invariants: (a) run Doctor before the first drive, on each fresh session and after any failure (reset or relaunch on wedged UI); (b) verify evidence survives every cleanup; (c) clean failed-iteration residue so nothing outlives its drive. Mark an unreachable feature `verified-unreachable` only with its concrete prerequisite and attempted route (an omitted prerequisite is drift).
5. **Triage**: wrong or missing user-POV description is doc drift (fix the map); working behavior the harness cannot drive is a harness gap (fix and re-drive live); broken app behavior is a product regression (report it, never paper over it in docs).
6. **Outcome**: report `clean`, `changed` (proven verification updates only; re-read every changed file, and commit or open a PR only when told) or `blocked` (exact blocker).

## Formal check

Use for concurrency, retries, state machines, parsers, unsafe code or high-cost invariants that tests miss.

- Pick the lowest-cost tool that answers the question (TLA+ for ordering/concurrency models, a code-level verifier for memory, overflow or data invariants, or generated inputs against real code if no verifier fits the language).
- Tie every model step 1:1 to real repo code and names, state bounds and assumptions plainly, and prove each property can fail by running it against a broken variant of the code before reverting the break.
- Record covered files, functions, bounds and the sync commit in the project-local verify skill. When auditing after code changes, diff from the sync commit, update the model or harness from the code before rerunning, re-prove it can still fail, and report whether each failure is verification drift or a real code bug (with a plain-language counterexample and introducing commit).
