# m4skills

Lean, self-contained skills for coding agents. Say what you want in natural language ("fix this", "half send", "sol loop") and the agent loads one skill instead of chaining through a dozen microskills.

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
| `work` | "fix", "make X do Y", "build", "tidy" | Handles coding end to end: strict reuse ladder that also covers repeated rules, fix/change/implement/tidy modes, old-against-new comparison, tests that must fail when a rule is removed, and a short report backed by command output. |
| `verify` | "verify", "prove this works", "set up verification", "audit the feature map", "prove this invariant" | Proves changes against the real app and feature map, builds and audits project-local `verify-*` skills, and runs formal checks on high-risk invariants. Its `scripts/break_check.py` breaks rules one at a time in a scratch copy and lists the ones your tests miss (needs Python 3.9+, git, macOS or Linux). |
| `ship` | "full send", "half send", "let me review" | Branches, builds, verifies, reviews, opens the PR, babysits checks and bots, and merges once the gate passes (or stops ready to merge on half send). |
| `pr` | "open a PR", "babysit" | Opens a problem-first PR with no model attribution, and watches checks and review bots without merging. |
| `review` | "review", "sol loop" | Has GPT Sol review the diff in one full round through any agent tool that can run it, or a cold read-only subagent otherwise. |
| `write` | docs, PR text, messages, "unslop" | Strips AI patterns from prose. |
| `harden` | "again", "stop doing X" | Turns a repeated mistake into a check that fails on it. |

## Credits

The philosophy and verification approach come from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (poteto), and `write` is adapted from its unslop skill. The lazy-senior reuse ladder in `work` comes from [ponytail](https://github.com/DietrichGebert/ponytail) by Dietrich Gebert. `ship`, `review` and `pr` are adapted from `full-send`, `full-stop`, `sol-loop`, `file-pr` and `babysit-pr` in [tstack](https://github.com/t3dotgg/tstack) by Theo Browne.
