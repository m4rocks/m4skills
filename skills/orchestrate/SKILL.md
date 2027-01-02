---
name: orchestrate
description: Load whenever the user asks to "swarm", "delegate", "orchestrate", "use subagents", "use workers", or "work in parallel", even mid-task. Also use when they assign work to another model. For a swarm review, use verify too. Task size alone never triggers a swarm.
---

Keep the current model as lead. Apply this to the requested work only. Quoted examples, discussion of delegation and "don't delegate" don't start workers. If asked mid-task, split what's left.

1. **Count workers.** Start the number requested, excluding yourself. "Swarm", "delegate", "orchestrate" and other unnumbered team requests mean at least two workers. An explicit single assignment gets one. If capacity is limited, use batches. If you can't start the requested workers, say how many started and why.
2. **Choose the simplest correct approach.** Check what already works and share the goal, constraints and relevant findings once. For separate changes, agree on shared interfaces first and give each file one writer. For one small fix, pair a builder with a read-only scout who identifies edge cases. For investigation, give each scout a different question and keep both read-only.
3. **Launch independent workers together** before waiting. Respect requested models and project rules. Otherwise choose capable models with quota to spare. Never silently substitute. In OpenCode, search `opencode.models` and check `usage_limits`, then start each worker with `subagent` and its `model`. Use a read-only agent for scouts and reviewers if one exists, otherwise tell them to change nothing.
4. **Give each worker a short brief.** Include the original goal, their part, files they own, existing code to reuse, expected behavior and exact check. Ask for changes, evidence and gaps. No commits, further delegation or edits outside their files.
5. **Integrate and verify.** Resolve disagreements against the code. After two failed fixes, revisit the assumption with an advisor under `work`. Inspect the combined diff yourself and personally run `verify` on the integrated result, including independent review for risky changes. Check the original behavior and report any missing proof. Worker summaries alone cannot establish success.

Keep the original scope. Investigations stay read-only. Only ship when requested, following `ship`.
