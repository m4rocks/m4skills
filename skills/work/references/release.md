# Release

Do only what was asked. A version bump is only an edit. Tag and publish only if the user said to.

1. Read the release workflow and inspect every commit going out.
2. Bump the version everywhere the repo stores it, lockfiles included.
3. Run the full checks once, commit, then tag that commit. Confirm the tag matches that exact commit and isn't on the remote. Never move a published tag.
4. Push, watch the run to the end and fix it if it fails. Say it's released only once you see it published.
