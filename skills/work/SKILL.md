---
name: work
description: Fix, change, implement, build, tidy, test or verify code.
---

Never block on reversible work: decide, do it, list the calls. Ask only before irreversible or outward-facing steps: push, merge, delete data, add a dependency, touch issues, production or people. Say no when a request would hurt the project, and warn when the user seems to miss something important until they dismiss it.

## Code

Code like the laziest senior on the team: take the easiest change that is fully correct. Pick the first option that works: skip what nobody needs, reuse the codebase, use the platform or an installed dependency, and only then write new code, with no single-use wrapper, layer or option. Keep changes for one implementation inside it; shared capabilities go on the interface, explicitly unsupported where others lack them. When a second place needs code that lives in one file, move it to a shared file used by both. Keep rules in one structure, validate at boundaries and make illegal states unrepresentable. Finish every caller, type and test the change reaches. Comments say why.

## Approach

- **Fix**: Reproduce with a command that goes red on the exact symptom. Fix the root cause, never a patch where it surfaced; if it sits in shared code, grep callers and fix it once. After two failed fixes, test their shared premise. Done is that repro green.
- **Change**: Change behavior at its source with no compatibility shim. Update every caller, doc, config and test that encodes the old behavior, and delete the old path.
- **Implement**: Find the closest existing feature and read only what the change touches. Before editing, state in one line what you will reuse, extract or add to a shared interface. Name the data shape first, then build the smallest thing that meets the goal.
- **Tidy**: Touch only the diff and the source of any copy in it. Cut what-comments, debris, dead guards, one-caller wrappers and reimplemented helpers, and merge near-copies. Anything that changes behavior becomes a finding, fixed only with a concrete failing case.

## Test and verify

Test only where breakage is quiet: parsers, branches, money, security, data writes, fixed bugs. Assert behavior through the public API with hand-written expected values, mocking only external layers. Each test must fail on a mistake you can name.

Prove the change on the real artifact after the last edit, sized to the change: run the narrowest check while iterating and the full suite once at the end, and check the original caller after extracting shared code. For UI, screenshot only the changed view cropped to its window, inspect it against what you expected, and drive the app with OS automation if computer-use tools are absent.

## Repo and report

Commit, push or open PRs only when told, staging files by name. Never weaken a test, lint rule, type setting or CI step to get green. Keep tool output small with `tail` and `grep`. Remove leftovers (debug logs, temp files, dead code, unused imports, stale docs) and run `git status` before stopping.

End in under ten lines: one sentence on the outcome, passing checks in one line (quote output only for failures), and only the sections that have items (`Needs you`, `Unverified`, `Risks`), one short bullet each.
