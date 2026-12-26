---
name: ship
description: Full send, half send, full stop, let me review, don't merge, or explicit autonomous merge.
---

Nobody is watching. Stay in the turn until done, without status messages.

- **Full send** (default): Take the work to a merged PR. Grants commits, pushing this branch, opening its PR, `--force-with-lease` after a rebase, merging once the gate passes, and any test method the proof needs, even where AGENTS.md says to ask first.
- **Half send** (`half send`, `full stop`, `let me review`, `don't merge`): Run the same loop, but stop with the PR ready to merge. Never merge, enable auto-merge, enter a merge queue or push to the default branch; turn off auto-merge or a queue already on, and check again before the last push.

## Loop

1. Branch, follow the `work` skill, and prove the change on the real artifact after the last edit (using the repo's `verify-*` skill and feature map if one exists).
2. Review with `review`, which skips small, low-risk changes. Also skip a pure bug fix whose repro went red to green. A blocker or should still disputed after your rebuttal means no merge.
3. Open the PR ready (not draft) with a repo-style title saying why it matters, a plain-prose body (problem, fix, one line on how you proved it, risk), and no model attribution.
4. Babysit: after each push, wait with `gh pr checks <n> --watch >/dev/null 2>&1; gh pr checks <n>`. Read only comments newer than the push (bodies cut to 500 chars with `--jq`). Verify each bot finding against the code: fix real ones (proving each fix before pushing), reply with a reason to the rest, list extras as follow-ups, and rebase when behind.
5. Read the gate in its own call. In full send, merge the repo's usual way in a call by itself. Never use `--admin` or another bypass; if the harness refuses the merge, stop as blocked and name the permission rule that would allow it.
6. End with a short, scannable report leading with the PR link and merge commit (or in half send: ready, waiting on required human approval, or blocked with the exact blocker and what you tried), plus short bullets for any non-obvious **Decisions**, **Risks** or **Follow-ups** when present.
7. In full send only, when m4code MCP tools are available, close the current session with `close_session` (find the id via `list_code_sessions`) after delivering the report. Without m4code, end the turn after the report.

## Gate

On the latest commit: proof covers the whole diff, required checks are green, bots are done with every finding answered, no review requests changes, and the branch is mergeable with no default-branch commit since the last green run touching its files. Check with `git fetch`, `gh pr view <n> --json state,isDraft,mergeable,mergeStateStatus,reviewDecision` and `gh pr checks <n> --required`.

If you cannot prove the change, cannot pass the gate, or would need a fragile hack as a last resort, finish everything else first, then ask through `ask_user` (when available) or your harness's question tool with the PR link and your recommendation first.
