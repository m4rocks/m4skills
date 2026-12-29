---
name: orchestrate
description: Use when the user asks for subagents, workers, parallel work, "delegate" or "orchestrate", gives the work to a named model, or when a multi-part feature splits cleanly across independent files. If the named model should only review, use verify.
---

You own the design, integration, final checks and every commit. Workers execute bounded slices in fresh contexts.

1. **Split by file ownership.** Give each worker disjoint files. Build shared types or contracts first yourself. Do a tiny piece yourself if explaining it takes longer than doing it.
2. **Pick worker models.** Use the models the user or project rules specify — never silently substitute another model. Otherwise pick capable fast models furthest behind their usage pace. In m4code, use `list_models` and `delegate`.
3. **Dispatch in parallel.** Launch every independent worker (typically 2–4) in one batch before waiting on any of them. Serialize only explicit dependencies.
4. **Keep worker briefs short.** A worker knows nothing about this session and doesn't need the orchestrator's playbook:
   > Goal: [what and why]. Your files: [list]. Others own: [list]. Reuse: [existing code].
   > Done when: [result to see, exact check command to run]. Don't commit, sub-delegate, or touch other files. Decide small details yourself.
   > Reply briefly with what changed and what you didn't check.
5. **Integrate and steer.** Answer small questions yourself. Send fixes back to the worker that owns those files. After two failed fixes, take over or escalate to a stronger model.
6. **Verify the combined result.** Read the full diff yourself — a worker's report isn't proof. Run the full checks once, then run `verify` (including an independent review on risky diffs) on the whole change yourself.
7. **Commit only if told.**
