# m4skills

Lean, self-contained skills for coding agents. Say what you want in natural language ("fix this", "half send", "review this") and the agent loads one skill instead of chaining through a dozen microskills. Every skill works standalone in any harness. When m4code MCP tools are present, skills use them as optional helpers, including the `delegate` family for subagents, advice, scouting, mechanical fixes and cross-family review.

## Install

With [skills.sh](https://skills.sh) (Claude Code, Codex, Cursor, Windsurf and others):

```bash
npx skills add m4rocks/m4skills
```

Or as a Claude Code plugin (prefixes skills with `m4:`):

```text
/plugin marketplace add m4rocks/m4skills
/plugin install m4@m4skills
```

## Skills

| Skill | Say | What it does |
|---|---|---|
| `work` | "fix", "make X do Y", "build", "any idea why", "tidy", "release", "go auto" | Handles coding end to end: picks a mode, asks an advisor when your words could mean something else, has the plan reviewed, reuses before writing, names the shared piece before adding a file, runs releases, and ends with a short report. "Investigate" edits nothing and ends with a proven cause and a fix to approve. "Go auto" asks nothing and lists its choices at the end. |
| `verify` | "prove it", "screenshots", "set up verification", "audit the feature map" | Proves changes in the real app, with screenshots for UI. Then a fresh subagent on the same model gets your exact words, uses the app and says whether you got what you asked for. Breaks rules on purpose only for money, security, data writes and parsers. Also builds and audits a repo's `verify-*` skill and runs formal checks. |
| `ship` | "full send", "half send", "commit and push", "merge it", "push to main", "wrap up", "sweep" | Full send ends with a merged PR. Half send ends with a PR ready to merge. Both use the two-round review. "Commit and push" and "push it" push the current worktree's branch without opening a PR. "Push to main" skips the PR and the review. "Wrap up" commits, pushes, deletes leftovers and closes the m4code session, which full send also does. Full send and wrap up remove the session's temporary verification files even outside the repo unless you ask to keep them. "Sweep" deletes merged branches and worktrees across the repo and asks about the rest. |
| `pr` | "open a PR", "babysit" | Opens a problem-first PR with no model attribution, or watches checks and review bots without merging. |
| `orchestrate` | "use subagents", "dispatch sonnet", "use deepseeks for this" | Splits work across workers with separate files, picks models by capability and quota, then checks and reviews the combined result. |
| `review` | "review this", "second opinion", "look for bugs" | Two different models with healthy quota review the change in sequence. The second sees any fixes from the first round. |
| `write` | docs, AGENTS.md, PR text, "unslop" | Strips AI patterns from prose. |
| `harden` | "again", "stop doing X", "never again" | Turns a repeated mistake into a check that fails on it. |

## Credits

The philosophy and verification approach come from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (poteto), and `write` is adapted from its unslop skill. The lazy-senior reuse ladder in `work` comes from [ponytail](https://github.com/DietrichGebert/ponytail) by Dietrich Gebert. `ship`, `review` and `pr` are adapted from the shipping, review and PR skills in [tstack](https://github.com/t3dotgg/tstack) by Theo Browne.
