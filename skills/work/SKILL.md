---
name: work
description: Always load before coding, debugging, investigating, refactoring, or testing. Use whenever asked to build, implement, fix, change, explain, diagnose, tidy, test, commit, push, bump versions, or tag releases.
---

Aim for code the next person can change in one place, with evidence that it does what the user needs. Green checks alone show neither.

## Start

- Carry the original symptom, constraints and requested proof across follow-ups, handoffs and worktree switches. Recheck source and build in the current checkout.
- Treat claims in the request, docs and earlier conclusions as leads. Before a design depends on one, confirm it in the source, the installed package's types or a quick run.
- When a claim turns out false, the goal still stands. If the request skips a step only because of that claim, the step is needed after all: do the smallest fix in the right place and say so first in the report. An explicit limit on scope still holds. If it leaves the goal unmet or unsafe, report that instead of done.
- Push back when a feature or workaround makes no sense, creates a dead end or costs more to maintain than it is worth. Offer the cleaner alternative and name blind spots until the user dismisses them.
- Once the direction is sound, decide reversible things yourself and list the calls. Don't silently expand scope or make fundamental product or architecture decisions. Ask before irreversible or outward-facing steps: push, merge, delete data, add a dependency, touch issues, production or people, or ship a fragile hack.

**Investigate only** means read-only. Unless the user wants the cause alone:

1. Trace one affected case from the data's source to the user's result and find the first place it goes wrong.
2. Test that explanation against a competing cause. For integrations, inspect both sides at the relevant version and check what the provider already supplies. Distinguish missing, empty, unsupported and discarded values.
3. Find the smallest safe remedy. Check it against the original case, a contrasting case and side effects the existing code avoids. Say what it leaves unsupported, or which check would settle an open question.

Cite the decisive source or observation, label predictions, and run every safe check before calling something unknown. Never change user settings to test a theory.

## Modes

- **Fix**: Reproduce the exact symptom with a command that goes red before you edit production code. Fix the root cause where it lives. Search for its callers and for copies of the same logic, and make the copies use the fixed version. Look for data the bug already damaged. After two failed fixes, test their shared premise.
- **Change**: Change behavior at its source with no compatibility shim. Update every caller, doc, config and test that encodes the old behavior, and delete the old path.
- **Implement**: Find the closest existing feature and read what the change touches. Name the data shape first, then extend existing pieces. "The same way X works" asks for X's code, not a copy of it.
- **Tidy**: Touch only the diff and the source of any copy in it. Cut debris, dead guards, what-comments, one-caller wrappers and near-copies. A behavior change becomes a finding, fixed only with a concrete failing case.

## Tools

When m4code MCP tools are available, use them as optional helpers. Prefer `architecture_map`, `architecture_lookup` and `lsp_*` before bulk reads or grepping, and use `run_check` for failure-focused build, lint and test output. Use `list_models` to choose a strong, fast or different-family model for `delegate`. Call `delegate_wait` only when nothing else can happen without the report. Otherwise keep working, or end the turn if the task allows it, and the report arrives as a message. Use the `delegate` family for bounded work:

- For advice, a second opinion or breaking a loop, call `delegate` with `read_only: true` on a strong model, ideally from a different model family.
- For scouting or bounded context gathering, call `delegate` with `read_only: true` on a fast model. State the exact output format and length cap in the prompt.
- For mechanical fix loops, call `delegate` with `read_only: false` on a fast model. Give it the failing command, diagnostics, affected files and a report length cap. On retries, reuse the same worker ID with `delegate_send`, unless its quota pool has run low.
- Use `delegate_list` to see active workers and `delegate_stop` to cancel work you no longer need.

Without m4code, use your agent's normal search, shell and subagent tools, and get a second opinion from a different model or a cold read-only subagent.

With or without m4code, do a job yourself when briefing it would take longer. Among the models good enough for the job, prefer the quota pool furthest behind pace on its weekly or longer window, soonest reset first, because unused quota expires. Use a pool that is low, nearly full on its short window or ahead of pace only if no other model qualifies. Limits can differ between models in one agent. Read them from `list_models` with m4code, otherwise from whatever usage your agent shows. Where effort is adjustable, use low for scouting and mechanical fixes and high or above for advice.

## Reuse before writing

Take the first step that fully solves it:

1. Delete or skip what nobody needs.
2. Reuse or extend code in the repo: components, hooks, helpers, types, styles, shared interfaces.
3. Use a framework feature, the standard library or an installed dependency.
4. Write new code, with no speculative options, extra layers or handling for inputs nobody sends.

Search twice before adding anything. First search for the **thing**: sibling features, shared folders and dependency manifests. Then search for each **rule** the change needs: a condition, formula, status check, default, format or error translation. A rule spelled out differently elsewhere is still the same rule.

### Share before you copy

Before the first edit, send this plan as a message, filled in:

```
Outcomes:  <each thing asked for, clause by clause> -> <file that delivers it>
Rules:     <rule> -> <where the repo states it now> -> reuse | extract | new
New files: <file> -> looks most like <existing file> -> both will use <shared piece>
```

"Mirrors X", "modeled on X" and "same pattern as X" are not plans. They mean a copy is coming, so the last column still has to name the piece that X and the new file will both use. If that piece does not exist yet, creating it is the first edit:

1. Move the common part of X into the shared piece, with the differences as parameters or slots.
2. Switch X to it and check that X behaves as before.
3. Write the new file as a thin caller holding only what is different.

Changing X for this is part of the task, not extra scope or risk to avoid. A copy leaves working code alone today, but the next person will fix one and miss the other. This covers whole pages, routes and handlers, components, markup, forms, request and error code and styles, as well as a rule that is one short expression. When the repo already holds several copies, merge them into the shared piece rather than add another. Calling the same small helpers does not count while the body around them is repeated. Write `nothing` in the last column only when the two would change for different reasons, and give the reason.

## Shape

- Put a cross-cutting rule (auth, permissions, tenant scoping, validation, error handling, headers, logging) at the framework's own seam: middleware, router guard, interceptor, layout, schema or type. It applies by default, exceptions name the exact method, path and condition, and the seam covers unsupported methods, content types and uncaught errors. Test: someone who adds a route tomorrow without reading the code gets the right behavior.
- Define a minimal interface for the first member of an open-ended family (providers, languages, adapters, formats). Keep one-off features concrete.
- When a feature does not fit the shared interface, rework the interface rather than adding a field or branch for one adapter.
- Keep each rule and each fact in one structure. Derive state and types from it instead of syncing copies. Make illegal states unrepresentable and reuse domain value types (`Money`, branded IDs) over raw primitives or joined strings.
- Parse untrusted data once at the boundary with the repo's schema library, container shape first, not with an unsafe cast. Use `Map` or own-property checks for untrusted keys. Trust typed values inside.
- Let errors keep their reason. Catch only to add context or translate at a boundary, and pass the original message or cause along.
- For stateful code, trace success, failure, cancellation and early returns. Identify who owns each resource, what keeps it alive and when it is released. Share cleanup logic when the obligations are identical.
- Never ship a fragile hack (hidden UI tricks, timing races, platform quirks) without explicit approval after clean options run out. Never weaken a security default to unblock something. Wire required security and lifecycle steps in code that runs and fails closed, not in a comment, and gate any dev-only relaxation on an explicit environment check.
- Finish every caller, type, test and doc the change reaches, and stay on the repo's typed path. Comments say why.

## Prove it

Before editing, read the `verify` skill to choose the proof. Size the proof to the change. A copy or styling edit needs step 4 only. Otherwise try to show yourself wrong, in this order:

1. **Old against new.** When you change code that already has callers, run the same ordinary and edge inputs through the old and new versions (`git show HEAD:<file>` or a scratch copy). Every difference must be one the user asked for. Undo the others, however sensible they look. In particular, don't start refusing, rounding or reformatting input that used to work: a stricter rule can block real files and people. Suggest it in the report instead.
2. **Break it.** Test where breakage is quiet: parsers, branches, money, security, data writes, fixed bugs. Use hand-written expected values through the public API and mock only external layers. A rule stuck in a page or template where no test reaches it belongs in a function that one can. Then break the risky rules by hand, following the `verify` skill.
3. **Review the diff** as the person who has to maintain it, and fix what you find:
   - Reread your plan. Is every outcome delivered? Open each new file beside the one it looks most like: if swapping a few names turns one into the other, go back and share them.
   - Which rule would someone still have to change in two places?
   - Which layer, type, option or guard has no use today? Remove it, unless it is the seam for a real family or protects a real input.
   - Which input worked before and fails now?
   - Which leftovers remain: debug logs, temp files, dead code, unused imports, stale docs?
4. **Drive the real thing last.** After the final edit, run the full suite once, follow the user's own path on the real artifact and check the result and side effects. Follow the repo's `verify-*` skill and feature map if there is one, and update the map if a mapped path changed. For UI, inspect a cropped screenshot of the changed view. Cover each requested surface, including mobile when in scope.

Use your own port and scratch folder, and stop only processes you started, by their ID.

## Before you stop

Run any check you skipped. Disclosing a skip does not replace running it. Check `git status`. Never weaken a test, lint rule, type setting or CI step to get green. Commit, push or open PRs only when told, and stage files by name.

For an authorized push or release:

- Inspect the full outgoing commit range and keep unrelated commits out, or ask.
- Before tagging, read the release workflow, compare the tag with the version in that exact commit and check whether it exists remotely. Never replace a published tag.
- Bound network waits, and on a timeout check the remote state before retrying. Verify the remote ref and match the workflow run by commit before you say it started. If asked to make sure it passes, follow it to the end. Claim publication only after checking the published release.

## Report

Write it from the tool output, not from memory. For each claim, find the command that shows it and copy the value you saw. Say "before the fix" only if you ran it before the fix, and "live" only if the real app answered. If you read the code and concluded something, say you read it.

Keep it under about 200 words, because a long report hides the line that matters. Lead with one or two sentences on the outcome, including anything the user asked for that is unmet or unsafe. Then only the sections that have items, in short bullets:

- **Shared**: for each new file, the existing file it looks most like and the piece both now use. If you have to write "mirrors" here, go back and share it before reporting.
- **Verified**: each outcome with the check that could have disproved it and what you saw. Give the break count out of the risky rules, such as "7 of 9 rules caught", and name the missed ones under Unverified.
- **Unverified**: everything else you would otherwise imply, including risky rules you did not break, steps you skipped and guesses about causes.
- **Decisions**: calls and tradeoffs the user might want to reverse.
- **Risks**, **Needs you**, **Blocked**: as they apply. Blocked means the environment stopped a check after you tried.
