# Sweep

This covers the whole repo, not only this session. "Clean up leftovers" after other work means only what this session made.

1. Run `git fetch --prune`. List worktrees, local and remote branches, stashes, and build or temp folders with their sizes. Also check outside git for orphaned worktree folders on disk, leftover screenshot/scratch folders under the home directory, repo-prefixed folders in the OS temp dir, and stray processes pointing at deleted worktrees or temp test folders.
2. A branch is merged if `git branch --merged` on the default branch lists it, or if its PR is merged and the branch has no commits after the PR's last one (`gh pr list --state merged --head <branch> --json number,headRefOid`). Squash merges only show up the second way.
3. Delete merged branches, local and remote, and their worktrees. Remove a worktree only if `git status` in it is clean and no open session or running process uses it (in OpenCode, check `opencode session list --format json`). Never use `--force`, except `git branch -D` for a branch you proved merged by its PR.
4. Never touch the default branch, the branch you're on, release branches or branches with an open PR.
5. Ask about everything else in one question: unmerged branches with their last commit, worktrees with changes, stashes, build folders with the space they'd free, and any orphaned folders, screenshots, temp dirs or stray processes found outside git. In auto, leave them and list them.
6. Report what you deleted and what is left. Leave the session open.
