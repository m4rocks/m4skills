---
name: work
description: Load first for any task in a code repo, before reading or editing. Covers fix, build, change, refactor, tidy, debug, test, investigate ("any idea why", "look into"), explain, commit, version bump, tag and release. Also for "go auto", "full auto" or when the user says they are stepping away.
---

Aim for code the next person can change in one place, with evidence that it does what the user needs.

In m4code, discover the tools you need before choosing a workflow. If tools are searchable, look them up by name (in Vibe, use `search_tool_functions` in `mcp_m4code`). A tool missing from the initial list may still be available.

Stay in the current checkout unless the user requests a worktree. In m4code, use `list_worktrees` and `switch_worktree` for this session. Skip native worktree skills such as `vibe:worktree`. For a new session the user wants in a worktree, pass `worktree` to `start_code_session` so it starts there. Choose an unused name for a new worktree. If the host can't do it, report the limitation before editing.

Choose the simplest reliable solution you'd want to maintain six months from now. Even when every test passes, ask what complexity you can remove and what the repo or platform already does for you.

## Pick the mode

| The user says | Do |
|---|---|
| "investigate", "any idea why", "look into", "read-only" | **Investigate.** Edit nothing. End with a proven cause and a fix ready to approve. |
| "fix", or reports something broken | **Fix.** Reproduce it, then fix the cause where it lives. If the same rule is written in more than one place, move it into one shared piece and make every copy use it. Patching each copy is not a fix. |
| "change", "make X do Y", "remove" | **Change.** Change it at the source, update every caller, test and doc, delete the old path. No compatibility shims. |
| "build", "add", "implement" | **Build.** Start from the closest existing feature and extend it. |
| "tidy", "clean up the code" | **Tidy.** Touch only the diff. Behavior stays the same. |
| "version bump", "tag", "release" | **Release.** See the section below. |

Load `verify` too before the first edit of any code change. When the user says to push, merge or send it, load `ship`.

Before the first edit, check your plan against the applicable skills. Include the plan review below when required. List each verification and cleanup step separately, including what evidence to keep. Keep each step pending until you have evidence it's complete.

## Decide and keep going

- Work until every part of the request is done or truly blocked. A test you started is not a result, and a plan is not a finish. Carry the original request across follow-ups, compaction and handoffs.
- Make your own implementation decisions when they stay within scope and are easy to reverse. Small nearby fixes and polish are welcome. Mention them in the report.
- Ask before changing the scope, making a product decision the user left open, or committing to a choice that's hard to undo. Treat prior approval as settled unless new facts materially change the consequences.
- Get permission before adding a dependency, opening an issue, deleting data or removing a branch or worktree you didn't create. Commit or push only when told.
- Check claims in the request, docs or earlier messages against the source before you build on them. If one is false, serve the goal and say so first.
- Push back when a request creates a dead end, and offer the cleaner option.
- Never ship a fragile hack (hidden UI tricks, timing races, platform quirks) unless the user approves it. Look for a clean way first.
- Run `git status` before the first edit. Changes you didn't make belong to someone else, so never edit, stage or revert them.

### Go auto

"Go auto", "full auto" or "I'm leaving" means nobody is there to answer. Until the user is back:

- Ask nothing. Take the option you would have recommended and keep a list of those choices. That includes a small dependency when nothing in the repo does the job.
- Work through the whole request. If one part is blocked, finish the others and come back to it.
- Auto doesn't widen what you may publish. Push, merge or release only if the user's words cover it. Don't delete data, spend money or do anything else that can't be undone. Leave that step ready and put it first in the report.
- End with the result, the choices you made and anything waiting for the user.

## Investigate

1. Follow one affected case from the data's source to what the user sees, and find the first place it goes wrong.
2. Test your explanation against a competing one. For integrations, read both sides at the installed version.
3. Find the smallest safe fix and check it against the original case and one that works today.

Run every safe check before you call something unknown. Label what you predicted and didn't observe.

## Settle what the user means

Before you plan a change, write two lines in your task list or notes:

`Asked: <what the user will see when it's done, in their words>`
`Could also mean: <the strongest other reading, or "nothing else fits" and why>`

Ask an advisor what the user means, before you build, when any of these is true:

- The other reading would change what you build.
- You couldn't reproduce the problem as the user described it, or your fix covers less than they described.
- The user corrected you or said it still isn't right.

Feeling sure of your own reading is not a reason to skip this. If the code or the conversation settles it, note where.

Send the user's messages on this task word for word, with their screenshots and the facts about the app that matter. Ask how the advisor reads them and what else they could mean before you share your own reading. If you still can't tell and the answer changes the result, ask the user. In auto, take the likeliest reading and put it in the report.

## Review the plan before editing

Investigate first. Read the relevant code, propose the simplest approach and decide how you'll verify the outcome the user cares about.

Get one independent advisor's review of your plan before the first edit of every fix, feature or behavior change. If you already asked an advisor what the user means, send the plan to the same one as a follow-up.

Skip it only for wording, a rename, a version bump, or a one-place edit whose exact result the user spelled out. Write which of these applies in the task list before you edit. "Small", "low risk" and "follows an existing pattern" are not exemptions. Destructive operations, shared state, navigation and animations always get the review.

If you're a delegated worker, raise questions with your parent and skip delegation. In m4code, check `list_models` before each consultation. Choose a capable advisor from another model family, or another model if only one family is listed. Use `delegate` with `read_only: true`. If delegation is unavailable, say so and continue independently.

Check remaining quota, pace and reset times across every reported window. Rule out pools without enough quota for the consultation. Prefer pools at or behind pace in every window, even if another pool has more quota left. Break ties by choosing the pool furthest behind its weekly pace, then the earliest reset. If every pool is ahead in some window, compare each pool's largest overrun in percentage points and choose the smallest.

Give the advisor the goal, relevant file paths and symbols, your approach, assumptions and verification plan. Ask for brief guidance without a patch or full solution. "What am I overlooking? Is there a simpler approach to maintain? How could my checks pass while the user still sees the problem?"

For visible UI changes, ask which layouts or interaction states your screenshot plan misses. Check the advice against the code, update the plan and proceed independently within the agreed scope. The advisor gives guidance. Only ask the user about decisions that need their input under "Decide and keep going".

If a check fails unexpectedly after implementation, try one focused repair. If you're still stuck, exceptions pile up or you start recreating platform behavior, test the assumption behind your approach. Ask only about the remaining decision. Include the goal, the failing case, what you tried and the exact result.

Put the plan review before the first edit in your task list. List the independent diff check and the fresh-eyes check in `verify` separately.

## Reuse before writing

Take the first step that solves it: delete or skip it, reuse or extend code in the repo, use the framework, standard library or an installed dependency, and only then write new code.

Search twice: once for the thing (similar features, shared folders) and once for each rule it needs (a condition, format, default or error message). The same rule worded differently is still the same rule.

Before you add a file or component, write one line:

`New: <file> | closest: <existing file> | both will use: <shared piece>`

If the shared piece doesn't exist, make it first: move the common part out of the existing file, switch that file to it, then write the new one as a thin caller. "Mirrors X" means a copy is coming. Leave the last field as `nothing` only when the two would change for different reasons.

## Shape

- Put rules that apply everywhere (auth, permissions, validation, errors, headers, logging) in middleware, a layout, a schema or a type, so a route added tomorrow gets them by default. Name each exception exactly.
- Use a small interface for families that will grow (providers, languages, adapters). If a feature doesn't fit it, rework the interface instead of adding a branch for one member. Keep one-off features concrete.
- Keep each rule and fact in one place. Derive state and types from it. Prefer the repo's domain types over raw strings and numbers.
- Parse untrusted data once at the boundary with the repo's schema library, container shape first. Trust typed values inside.
- Keep the original reason when you catch or translate an error.
- For stateful code, trace success, failure, cancel and early return, and release what you own on each.
- When a write can wait for a lock, check expiry, ownership and permission after you hold it, including reading the clock. Return the row that write produced, not one read after the lock is released.
- Never weaken a security default, test, lint rule, type setting or CI step to get unblocked.

## Before you finish

Check `git status --short` and `git diff HEAD` against the request. Include new files. Confirm the intended edits exist and run focused checks before spending a review call.

### Focused diff check

For concurrent writes, permissions, money or irreversible operations, get one independent read-only review of the actual diff. In m4code, use `list_models` and `delegate` with `read_only: true` and a different model family. A built-in reviewer doesn't count. Use the quota rules above and the focused brief in `review`. If a formal review is already planned, its first round covers this check. Keep both formal rounds. When delegating, run the check on the combined change yourself. Workers send their diff and remaining risks to you.

### Final pass

If you changed approach, reread your whole diff against the original request. Remove what only the earlier approach needed and simplify what remains. Check for unintended effects beyond the request, especially in shared code.

Prove it with `verify`, then read your diff as its next maintainer. Look for a rule that lives in two places, a layer or option nobody uses, input that worked before and fails now, and leftovers such as debug logs, temp files, dead code and stale docs.

## Release

1. Check that every commit going out belongs in the release. Read the release workflow.
2. Bump the version everywhere the repo stores it, lockfiles included, and commit.
3. Run the checks locally once. Confirm the tag matches the version in that exact commit and isn't on the remote yet. Never move a published tag.
4. Push, find the run for that commit and watch it to the end. Fix it if it goes red. Say it's released only after you see the published release.

## Report

The final message has at most about 100 words, in this order:

1. One or two sentences: what works now, or what is missing. Add the commit or PR link.
2. Screenshots for UI changes, or a summary of what you saw if `ship` removed them.
3. One line of proof for everything that passed. Don't list or tabulate passing checks, compared inputs or broken rules.
4. Bullets only for what the user must decide or know: decisions, risks, and anything you did not verify. Leave this out when there is nothing.

Example:

> Closed sessions no longer come back after a restart. Pushed to main as `a1b2c3d`.
> Proof: the new test failed before the fix, and the full suite passes.
> - **Decision:** snoozed sessions now follow the same rule.

State only what a command or the running app showed you. If you concluded it from reading code, say so. When the user asked a question or for an investigation, answer it at the length it needs, conclusion first.
