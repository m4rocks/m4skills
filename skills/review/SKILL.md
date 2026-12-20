---
name: review
description: Review, sol loop or second opinion on a change.
---

Skip for small local changes unless asked. Get one full review from GPT Sol through whatever agent tool can run it, else from one cold read-only subagent. Brief it with repo path, base commit, goal, out-of-scope and check results, and let it run `git diff` itself. Ask for bugs, fragile hacks, hand-rolled code that duplicates an existing repo helper, component or installed dependency, copy-pasted blocks within the diff, hard-coding the first member of an extensible domain into its host or over-abstracting a one-off feature, changes that bypass a shared interface or let sibling adapters drift with one-off/unused properties, and cross-cutting rules wired as opt-in helpers repeated at call sites instead of default-on middleware, interceptors, or boundary wrappers, each with file:line labeled `blocker`, `should` or `nit` (fragile hacks are `blocker`; reuse violations are `should` or `blocker`, never `nit`). Verify each, fix with the smallest change, rebut with evidence, list extras as follow-ups.
