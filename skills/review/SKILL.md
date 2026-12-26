---
name: review
description: Review, sol loop or second opinion on a change.
---

Skip for small, low-risk changes unless asked. Get one full review from a strong cold reviewer in a different model family than the author whenever another strong family is available, for example Claude reviewing Gemini, Mistral, DeepSeek or GPT, or GPT or Gemini reviewing Claude.

When m4code is available, call `list_models` to pick a strong model from another family, then call `delegate` with `read_only: true`. Call `delegate_wait` only when nothing else can happen without the report. Otherwise keep working, or end the turn if the task allows it, and the report arrives as a message. Without m4code, use a native reviewer in another family if your agent exposes one, or a cold read-only subagent on another strong family. If no other family is available, use the strongest cold read-only reviewer and note the limitation.

Among the strong models from another family, prefer the quota pool furthest behind pace on its weekly or longer window, soonest reset first, because unused quota expires. Use a pool that is low, nearly full on its short window or ahead of pace only if no other model qualifies. Limits can differ between models in one agent. Read them from `list_models` with m4code, otherwise from whatever usage your agent shows. Run the reviewer at high effort or above where the model supports it.

## Reviewer brief

Brief the reviewer with the repo path, base commit, goal, out-of-scope items and check results. On some agents, such as OpenCode and Antigravity, read-only reviewers cannot run shell commands like `git diff`, and prompts have length limits. Write the diff, or a changed-file summary plus the diff, to a temporary file inside the workspace or a scratch directory, or pass it cleanly when it fits. Tell the reviewer to read that file and inspect the codebase read-only. Delete the temporary file afterward. Treat a missing verdict or any uncovered file as an incomplete review, and rerun or cover the gap.

Ask for bugs, fragile hacks, weakened framework security defaults or comment-only and uncalled security and lifecycle wiring, hand-rolled code that duplicates an existing repo helper, component, domain value type, framework built-in, or installed dependency, copy-pasted blocks within the diff (including forms, client fetch and error glue, and styles), a business rule restated somewhere the repo already defines it even when worded differently, inputs that worked before and now fail, tests that stay green when the rule they name is removed, catches that discard the reason, hard-coding the first member of an extensible domain into its host or over-abstracting a one-off feature, changes that bypass a shared interface or let sibling adapters or scripts drift (including dropping out of typechecking), stored synced state that can drift, parallel type declarations, delimiter-joined composite keys, unsafe casts, decoders missing container-shape checks before optional fields, untrusted plain-object key lookups, and cross-cutting rules wired as opt-in helpers, over-broad public opt-outs, or incomplete boundary contracts (content-type, unsupported methods, uncaught errors) instead of complete default-on middleware, interceptors, or boundary wrappers. Require each finding at file:line labeled `blocker`, `should` or `nit`. Fragile hacks and weakened security defaults are `blocker`; reuse violations are `should` or `blocker`, never `nit`.

Verify each finding, fix with the smallest change, rebut with evidence and list extras as follow-ups.
