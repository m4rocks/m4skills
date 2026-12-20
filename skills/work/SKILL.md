---
name: work
description: Always load before coding, debugging, investigating, refactoring, or testing. Use whenever asked to build, implement, fix, change, explain, diagnose, tidy, test, commit, push, bump versions, or tag releases.
---

## Start here

Carry the original symptom, constraints and requested proof across follow-ups, handoffs and worktree switches. Recheck the relevant source and build in the current checkout. Treat earlier conclusions as leads until supported by evidence.

**Investigate only** means stay read-only. Unless the user asks for cause alone, complete all three steps before answering.

1. Trace one affected case from the source of the data through each transformation to the user's result. Identify the first place the actual behavior diverges from the expected behavior.
2. Test the explanation against a competing cause. For integrations, inspect both sides at the relevant version. Check what the provider already supplies before proposing extra calls. Distinguish missing, empty, unsupported and discarded values.
3. Identify the smallest safe remedy. Check it against the original case, a contrasting case and any side effect the existing code avoids. State what it would still leave unsupported. If no remedy is established, name the unresolved fact and the check that would settle it.

Cite the decisive observation or source for each conclusion. Label predictions and separate source inspection from runtime observations. Exhaust safe, available checks before reporting an unknown. Never change user settings to test a theory.

**Fix** includes diagnosis. Capture the original failure before editing production code. Read the verify skill before choosing how to prove a change. Apply the remaining implementation steps only to authorized changes.

Own the codebase long-term, not just the current request. Think about how a change fits the product and architecture months from now instead of tunnel-visioning on the concrete example in the prompt (a bug report on one file or language does not mean hard-coding for only that case). Push back and say no when a feature, design, or workaround doesn't make sense, creates a dead-end architecture, or isn't worth its ongoing maintenance cost; propose the cleaner alternative (or recommend skipping it) and warn on blind spots until the user explicitly dismisses them. Small, tasteful polish within the asked scope is fine, but unless invited to go open-ended, don't silently expand scope or make fundamental product or architectural decisions on your own—design the seam cleanly and ask when a broader direction needs a call.

Never block on reversible work once the direction is sound: decide, do it, list the calls. Ask before irreversible or outward-facing steps: push, merge, delete data, add a dependency, touch issues, production or people, or ship a fragile hack.

## Code and reuse

Code like the laziest senior on the team: take the smallest change that is fully correct. Follow the reuse ladder in strict order and stop at the first step that works:

1. Delete or skip what nobody needs.
2. Reuse or extend existing repo code: components, hooks, helpers, types, styles and shared interfaces.
3. Use the framework's built-in primitives (sessions, middleware, actions, routing, standard library) or an installed dependency before hand-rolling crypto, parsers, or plumbing.
4. Write new code only when steps 1 to 3 cannot cover it, with no speculative options or unnecessary layers.

Before adding any new function, component, type or file, check sibling features, shared directories (`components/`, `hooks/`, `utils/`, `shared/` or similar), and dependency manifests (`package.json`, `Cargo.toml`, etc.), not just a single guessed symbol name. "Slightly different" is never a reason to duplicate: parameterize or extend the existing piece, or split the shared core from a thin variant. Never copy-paste a block or build a local twin for another view. When a second caller needs code that lives in one file, extract it to a shared module and have both call it. Reuse applies equally to markup/forms, client request/error glue, and styles—not just server utilities. Keep sibling modules, components, and scripts on the same typed compilation path instead of dropping out of typechecking via untyped inline escape hatches.

Never ship a real hack (hidden UI tricks, timing races, undocumented platform quirks, brittle shims) to force a requested result. Exhaust clean options first; small, self-contained pragmatic compromises are fine. Refuse and ask only as a last resort when the only remaining path is a fragile hack not worth the maintenance risk, and add it only if the user explicitly approves it. Never weaken or disable a framework security default to unblock a test or client without proving the replacement enforces the same boundary, and never leave required security, deployment, or lifecycle wiring (prod secrets, HTTPS flags, window rollover, cleanup) to a comment or uncalled export—wire it structurally or gate dev-only relaxations explicitly on environment/runtime checks and fail closed otherwise.

Abstract along obvious extension axes, not around one-off features. When building the first member of an open-ended family (languages, providers, themes, adapters, formats), define a minimal interface or seam and implement the first member behind it instead of hard-coding it into the host—no speculative hooks beyond what it needs today. Keep one-off views and features (e.g. a usage card) concrete, extracting only the reusable primitives inside them (e.g. a usage bar).

Keep sibling implementations consistent: never let adapters drift apart by bolting on one-off or unused properties that only one adapter needs. When a new feature does not fit the existing interface cleanly across siblings, rethink and refactor the abstraction so it fits coherently rather than leaving dead fields on other adapters or scattering special-case branches in callers; keep purely internal details inside the implementation. Keep rules in one structure, derive state instead of storing synced fields or booleans that can drift, and encode invariants in the type itself (not a helper comment) so illegal states are unrepresentable. Reuse existing domain value types (e.g. `Money`, branded IDs, structured tuple/record keys) instead of dropping to raw primitives or delimiter-joined strings, and derive types from one authoritative source (schema, component props, or base type) instead of parallel declarations. Parse untrusted data at boundaries with the repo's schema/decoder library—validating container/object shape before optional fields—rather than unsafe casts, use explicit safe lookups (`Map`/dict or own-property checks) for untrusted keys instead of plain-object indexing, and trust typed values inside without redundant guards. Finish every caller, type and test the change reaches. Comments say why.

Enforce cross-cutting rules structurally, not by memory. Never implement a concern that applies across routes, handlers, requests, or views (auth, permissions, tenant scoping, validation, error handling, headers, logging) as an opt-in helper that every caller must remember to invoke. Wire it once into the framework's or architecture's native seam (middleware, router guard, client interceptor, layout/provider, schema, or type boundary) so it applies by default and only explicit exceptions opt out—scoped to the exact method, path, and condition; close the whole boundary contract at that seam (including content-type checks, unsupported methods, and uncaught-error serialization), not just happy-path branches. Newcomer test: if someone adds a new route or feature tomorrow without scouting the codebase, the right behavior should happen automatically—if forgetting a helper call breaks it, you wired it at the wrong layer.

## Approach

Before the first edit in any mode, state in one line what existing code you will reuse, extend or extract (or why nothing in the repo fits).

- **Fix**: Reproduce with a command that goes red on the exact symptom. Fix the root cause, never a patch where it surfaced; if it sits in shared code, grep callers and fix it once. After two failed fixes, test their shared premise. Rerun the same repro after the fix, then complete Test and verify below.
- **Change**: Change behavior at its source with no compatibility shim. Update every caller, doc, config and test that encodes the old behavior, and delete the old path.
- **Implement**: Find the closest existing feature and read only what the change touches. Name the data shape first, then build the smallest thing that meets the goal by extending existing pieces.
- **Tidy**: Touch only the diff and the source of any copy in it. Cut what-comments, debris, dead guards, one-caller wrappers and reimplemented helpers, and merge near-copies. Anything that changes behavior becomes a finding, fixed only with a concrete failing case.

## Test and verify

Test only where breakage is quiet: parsers, branches, money, security, data writes, fixed bugs. Assert behavior through the public API with hand-written expected values, mocking only external layers. Each test must fail on a mistake you can name.

For each requested outcome, record the action, expected result and observed result on the final build. Mark missing evidence unverified. A green build is not proof. Prove the change on the real artifact after the last edit, sized to the change: run the narrowest check while iterating and the full suite once at the end, and check the original caller after extracting shared code. If the repo has a project-local `verify-*` skill and feature map, follow it and update the map if the change altered a mapped user path. Otherwise drive the real user path directly, capture the action, resulting state and side effects, and keep proof artifacts intact across cleanup. For UI, screenshot only the changed view cropped to its window, inspect it against what you expected, and drive the app with OS automation if computer-use tools are absent; unit or DOM tests do not replace live UI proof. Never skip a verification you can run.

## Before reporting success, committing or pushing

- Finish all runnable checks first. A pending check means wait for its result. A skipped runnable check means run it now. Disclosing a skip does not finish the task. If the user explicitly waives a check, report the gap.
- Exercise each requested surface separately, including desktop and mobile when both are in scope. Check the repo's documentation requirements and update affected docs. Recheck after changes.
- For an authorized push, inspect the full outgoing commit range. Staging by filename does not isolate earlier commits. If unrelated commits would go out, isolate the requested change safely or ask before publishing them.
- For a release tag, read the release workflow and compare the proposed tag with the authoritative version in the exact commit to be tagged. Resolve any mismatch before tagging. Check whether the tag already exists remotely. Never silently replace a published tag.
- Bound network waits. After a push, verify the remote ref resolves to the intended commit. On timeout, check remote state before retrying. Confirm the matching workflow run by ref and commit before saying it started. If asked to ensure it passes, follow it to completion. Claim publication only after checking the published release.

## Repo and report

Before stopping, scan `git diff` for any newly added helper, component, type or repeated block that duplicates existing repo code, appears twice, or introduces a fragile hack, and fold or fix it. Remove leftovers (debug logs, temp files, dead code, unused imports, stale docs) and run `git status`. Commit, push or open PRs only when told, staging files by name. Never weaken a test, lint rule, type setting or CI step to get green. Keep tool output small with `tail` and `grep`.

End with a short, scannable report: 1–2 sentences on the outcome, then only the bold-headed sections that have items (short bullets, no fluff; quote tool output only for failures):

- **Verified**: checks with outcomes, live observations and evidence links. Separate partial coverage from proven results.
- **Decisions**: non-obvious calls or tradeoffs made and why.
- **Risks**: caveats, edge cases or follow-ups worth watching.
- **Needs you**: approvals or actions waiting on the user.
- **Blocked**: only checks genuinely blocked by the environment after trying (name the blocker and what you tried), never runnable checks you skipped.
