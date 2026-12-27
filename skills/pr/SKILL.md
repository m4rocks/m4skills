---
name: pr
description: Open, create or file a PR and stop there, or babysit, watch or monitor an existing PR. For "full send", "half send", "commit and push" or "merge it", use ship instead.
---

## Open

Branch if you're on the default branch, rebase, and check that this branch has no PR yet. Open it ready, not draft. The title follows the repo's style and says why it matters. The body is plain prose: the problem, the fix, how you proved it, screenshots of UI changes, and risk. No AI attribution.

## Babysit

After each push run `gh pr checks <n> --watch >/dev/null 2>&1; gh pr checks <n>`. Read only comments newer than the push, cut to 500 characters with `--jq`. Check each bot finding against the code: fix the real ones and prove the fix before pushing, answer the rest with a reason, and list extras as follow-ups. Rebase when behind. Stay silent while nothing changes. Never merge unless told.
