---
name: ship
description: Load every time the user says "full send", "half send", "commit and push", "push it", "push to main", "merge it", "open a PR", "create a PR", "file a PR", "babysit", "wrap up", "sweep", "clean up branches / worktrees", "let me review", "full stop" or "don't merge", even mid-session with other skills already loaded. Pushes the current branch, opens or babysits a PR, takes work to a ready or merged PR, updates main, and wraps up a session.
---

Use the user's latest words to pick one row:

| The user says | Do | Session |
|---|---|---|
| "commit" | Commit and stop. | open |
| "commit and push", "push it" | **Push** | open |
| "push to main", "merge to main", "straight to main" | **Main** | open |
| "open a PR", "create a PR", "file a PR" | **Open PR** and stop | open |
| "babysit", "watch the PR" | **Babysit PR** without merging | open |
| "half send", "let me review", "don't merge", "full stop" | **PR** (with reviews), ready but not merged | open |
| "full send", "merge it" | **PR** (with reviews), merged, then **Clean up** | close |
| "wrap up" | **Push**, then **Clean up** | close |
| "sweep", "clean up all branches" | Read `references/sweep.md`. | open |

The user's words override any step. "Half send and wrap up" means do both, in that order. "Let me review", "don't merge" and "full stop" mean half send only while you're shipping. Otherwise just stop. "Tell it to wrap up" is about another session.

**Always:** finish `verify` before the first commit, unless it already passed on this code. Stage only your own changes, by file name, and read the staged diff. Add no AI attribution. Never use `--admin`, and never force-push except `--force-with-lease` on your own PR branch after a rebase. Afterward, confirm the remote has your commit.

## Push

Push to the same branch name on the remote. Don't open a PR or switch branches. If there's no branch, ask where to push. Stop any processes you started and remove scratch copies and temp files.

## Main

Commit, fetch, rebase onto the remote main and read every commit going out. Run the full tests once on that result, then push to the remote main. Don't open a PR, merge one or add a review beyond what `verify` needs, unless asked. If someone else's uncommitted changes block the rebase, use a temporary worktree and remove it once pushed. Stop your processes and delete scratch copies and temp files; keep only screenshots you embed in the final reply.

## Open PR / Babysit PR

- **Open PR:** branch if on the default branch, rebase, and check this branch has no PR yet. Open it ready, not draft. Say in plain prose what was wrong, what you changed, how you proved it and any risk. Add screenshots for UI. Stop there.
- **Babysit PR:** after each push, run `gh pr checks <n> --watch >/dev/null 2>&1; gh pr checks <n>`. Read only comments newer than the push. Check each against the code, fix and prove the real ones, and answer the rest with a reason. Rebase when behind. Never merge unless told.

## PR (half send / full send)

1. Finish two rounds of **Independent review** in `verify` (with third-party models). A round `verify` already ran on this code counts as the first.
2. **Open PR** (above), then **Babysit PR** until required checks pass on the latest commit, no review asks for changes, comments are answered, it can merge, and its screenshots show the final UI.
3. **Half send:** stop here and don't turn on auto-merge or join a merge queue. Stop your processes and delete scratch files, but keep the screenshots. **Full send:** merge the repo's usual way and confirm it merged.

## Clean up

1. Confirm your work is on the remote. If it isn't, stop and say why.
2. Stop every process tree you started, including child processes spawned by test runners or dev servers. Delete this session's temp files, scratch copies, temporary worktrees and screenshots, including any outside the repo. Summarize visual results in prose without linking deleted screenshots. Keep what the user asked for, and leave other sessions' files alone.
3. Remove this session's worktree if it's clean, pushed and not shared. Never remove the main checkout or an unmerged branch. After a merge, delete its branch too, local and remote. In OpenCode, move this session to the main checkout with `opencode.session.move`, end the turn, then use `opencode.worktree_remove` when you resume.
4. Verify every temp path, scratch copy and removed worktree folder is actually gone from disk — a clean `git status` or `opencode.worktree_list` does not catch leftover directories (such as ignored `node_modules` or locked folders). If anything remains, report the exact path and why, and leave the session open.
5. With opopencode, call `close_session` on this session (`$OPENCODE_SESSION_ID`) **before** you write the report. Leave it open if any cleanup failed.

## Report

In about 100 words: the commit or PR link, whether it's merged, one line of proof, and anything left or undecided.

**Blocked?** Finish everything else, leave the session open, and ask the user with the exact blocker and what you recommend. In auto, report it instead.
