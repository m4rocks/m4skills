# m4skills

Short skills for coding agents, written so small models follow them too. Say what you want in natural language ("fix this", "half send", "review this"). They work with any model in any harness, and use m4code's tools when they're present.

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
| `work` | "fix", "build", "any idea why", "release", "go auto" | One checklist for every code change: say what was asked, ask an advisor if unclear or risky, change it, prove it, report. Investigations edit nothing. |
| `verify` | "prove it", "screenshots", "review this", "second opinion" | Proves the change in the real app (including adversarial edge-case checks), runs fresh-context independent review when needed, and gets fresh eyes on the result. |
| `orchestrate` | "use subagents", "parallel work", "delegate" | Splits multi-part work across parallel workers with disjoint files and short briefs, then integrates and verifies the combined result. |
| `ship` | "commit and push", "push to main", "open a PR", "babysit", "half send", "full send", "wrap up", "sweep" | Handles pushing, opening/babysitting PRs, half send (ready PR), full send (merge + clean up), and session wrap-up. |
| `write` | docs, PR text, "unslop" | Keeps prose plain and concrete. |
| `harden` | "again", "stop doing X", "never again" | Turns a repeated mistake into a check that fails on it. |

Before adding a rule, find one it can replace. `work` and `verify` load together on every code change, so keep the pair tight. Put rare jobs in `references/`.

## Credits

The philosophy and verification approach come from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (poteto), and `write` is adapted from its unslop skill. The lazy-senior reuse ladder in `work` comes from [ponytail](https://github.com/DietrichGebert/ponytail) by Dietrich Gebert. `ship` and the independent review flow in `verify` are adapted from the shipping, review and PR skills in [tstack](https://github.com/t3dotgg/tstack) by Theo Browne.
