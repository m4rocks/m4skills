---
name: pr
description: Open, create, file, babysit, watch or monitor a PR.
---

## Open

Branch if on the default branch, rebase, and check no PR exists for it. Write the title in the repo's style, saying why it matters. Body in plain prose: the problem in a sentence or two, the fix, evidence (checks, proof artifacts), and risk. No model attribution. Open it ready, not draft.

## Babysit

After each push, wait with `gh pr checks <n> --watch >/dev/null 2>&1; gh pr checks <n>`. Read only comments newer than the push, bodies cut to 500 chars with `--jq`. Verify each bot finding against the code: fix real ones (proving each fix before pushing), reply with a reason to the rest, and list extras as follow-ups. Rebase when behind. Stay silent while nothing changes. Never merge unless told.
