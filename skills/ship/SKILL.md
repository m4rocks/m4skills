---
name: ship
description: Load every time the user says "full send", "half send", "commit and push", "push it", "push to main", "merge it", "wrap up", "sweep", "clean up branches / worktrees", "let me review", "full stop" or "don't merge", even mid-session with other skills already loaded. Pushes the current branch, takes work to a ready or merged PR, updates main, and wraps up a session.
---

Pick the mode from the user's latest words:

| The user says | Mode | Finished when |
|---|---|---|
| "full send", "merge it" | **Full send** | the PR is merged, leftovers are gone, the session is closed |
| "half send", "full stop", "let me review", "don't merge" | **Half send** | the PR is ready to merge but not merged, temp files are gone, the session stays open |
| "commit and push", "push it" | **Push** | the remote has the commit on the current worktree's branch and the session stays open |
| "push to main", "commit and push to main", "commit to main", "merge to main", "straight to main" | **Main** | the commit is on the remote main branch |
| "wrap up" | **Wrap up** | everything is pushed, leftovers are gone, the session is closed |
| "sweep", "clean up all branches / worktrees" | **Sweep** | merged leftovers across the repo are gone, the user has a list of the rest |

"Commit" alone means commit and stop. "Wrap up" can follow another mode ("half send and wrap up"): finish that mode first. "Tell it to wrap up" is about another agent, not this session. Full send always goes through a PR, however small the change. The user's words override any step, such as "no review", "don't wait for CI" or "have neon review it". Before the first commit in any mode, finish `verify`, including its fresh-eyes check, unless it already passed on this code.

Full send and half send give you permission to commit, push this branch, open its PR and use `--force-with-lease` after a rebase. Full send also lets you merge. Only full send and wrap up close the session, unless the user asks. Don't stop to ask or hand the work back until the mode is finished or blocked.

## Full send and half send

1. **Finish and prove the change** with `work` and `verify`. Keep local tests narrow, because CI runs the full suite.
2. **Complete the `review` skill** before opening the PR. Count rounds already completed on this change, including reviews of the combined diff. If a required round is blocked, follow "Blocked".
3. **Open the PR**, or update the one this branch has. Branch first if you're on the default branch, and stage only your files by name. Open it ready, not draft. The title follows the repo's style and says why it matters. The body is plain prose: the problem, the fix, how you proved it, screenshots of UI changes, and risk. No AI attribution.
4. **Babysit it.** After each push run `gh pr checks <n> --watch >/dev/null 2>&1; gh pr checks <n>`. Read only comments newer than the push. Check each bot finding against the code, fix the real ones and answer the rest. Rebase when behind.
5. **Check the gate** on the latest commit: required checks are green, findings are answered, no review requests changes, and the PR is mergeable. Use `gh pr view <n> --json state,isDraft,mergeable,mergeStateStatus,reviewDecision,body` and `gh pr checks <n> --required`.
   For visible UI changes, open the screenshots from the PR and confirm they show the final behavior in every affected layout and state. Check both desktop and phone when both changed. Replace missing, stale or broken images before merging or reporting the PR ready. If you can't, follow "Blocked" unless the user explicitly waived that check.
6. **Full send: merge** the repo's usual way, in a call of its own, then confirm it merged. Never use `--admin` or another bypass. **Half send: never merge**, turn on auto-merge or join a merge queue.
7. **Full send:** follow "Session cleanup" after merging, then delete this work's branch, local and remote, and its worktree. **Half send:** stop your processes and remove scratch copies and temp files. Keep evidence for review. Never remove uncommitted work or another session's files.
8. **Report.** Full send closes the session first, as described below. Half send leaves it open for the user's verdict.

## Push

Stay in the requested worktree, defaulting to the current one. Check its branch and remote before committing. If HEAD is detached or the destination is ambiguous, ask where to push. Stage only your files by name, commit, run the relevant checks and push to the same branch name on the remote. Set the upstream if missing. Confirm the remote branch has your commit. Do not open or merge a PR, create a local branch, switch branches or force-push.

## Main

Stage only your files by name and commit. Fetch, rebase, run the full suite once, push, and confirm the remote has your commit. If main has moved and someone else's uncommitted changes block the rebase, do it from a temporary worktree and leave their files alone. Merge an existing PR only if the user asked to merge. No new PR and no review. Clean up temp files and leave the session open.

## Wrap up

1. Commit only this session's files by name and push the current branch if needed. Don't open a PR, start a review, wait for CI or merge. Confirm the remote has your commit before removing anything. If the push failed, leave the session open and say why.
2. Follow "Session cleanup" below. Check `git status` in the original checkout. Leave other people's changes alone and mention them.
3. Remove only this session's clean, pushed worktree. Keep unmerged branches. Never remove the main checkout or a shared worktree.
4. Close the session, then report the branch, commit and cleanup result. If work would be lost or cleanup failed, leave the session open and say why.

## Session cleanup

For full send and wrap up, clean up before removing the worktree or closing the session. This overrides the usual instruction to keep verification evidence.

1. Review the whole session's commands and output paths, including copies saved outside the repository. Stop only processes this session started.
2. Remove this session's temporary files, scratch folders, build output and local verification evidence, including screenshots, animation frames, recordings and logs. Keep requested deliverables and anything the user explicitly asked to keep. In shared folders, remove only files you can attribute to this session. Never delete a shared folder or another session's files.
3. Recheck each location you used. A clean `git status` cannot show ignored files or files outside the repository. If cleanup fails or ownership is unclear, leave the session open and report the remaining paths and why.

When removing this session's worktree in m4code, record its full path, branch and verified commit first. If you are in it, call `switch_worktree` for `main` and end the turn immediately. On resumption, continue cleanup without committing or pushing again. Confirm the original target with `list_worktrees`, call `delete_worktree` with its full path without discarding files, and verify removal before closing.

## Sweep

This covers the whole repo, not only this session. "Clean up leftovers" after other work means only what this session made.

1. Run `git fetch --prune`. List worktrees, local and remote branches, stashes, and build or temp folders with their sizes.
2. A branch is merged if `git branch --merged` on the default branch lists it, or if its PR is merged and the branch has no commits after the PR's last one (`gh pr list --state merged --head <branch> --json number,headRefOid`). Squash merges only show up the second way.
3. Delete merged branches, local and remote, and their worktrees. Remove a worktree only if `git status` in it is clean and no open session or running process uses it (`list_code_sessions` in m4code). Never use `--force`, except `git branch -D` for a branch you proved merged by its PR.
4. Never touch the default branch, the branch you're on, release branches or branches with an open PR.
5. Ask about everything else in one question: unmerged branches with their last commit, worktrees with changes, stashes, and build folders with the space they'd free. In auto, leave them and list them.
6. Report what you deleted and what is left. Leave the session open.

## Close, then report

Only close after session cleanup succeeds. In m4code, full send and wrap up count as the user asking to close this session. Find its id with `list_code_sessions` (marked "this session") and call `close_session` **before** you write the report. The session closes when your turn ends, so the report still arrives. If you write the report first, the turn ends and the session stays open. Without m4code, skip this.

Make the report your last message, in about 100 words. For wrap up, give the branch, commit and cleanup result. For a PR, give its link and merge commit or say "ready to merge". Include retained screenshots, one line of proof and any decisions, risks or gaps. Summarize visual results without linking deleted files. Don't list passing checks.

## Blocked

If you can't prove the change, pass the gate or avoid a fragile hack, finish everything else first. Leave the session open and ask with `ask_user` or your agent's question tool. Give the PR link, the exact blocker and your recommendation.
