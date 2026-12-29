# Create or audit a repo's verification skill

## Create a verification skill

Write it for an agent that opens it cold, in the middle of a task.

1. Learn from the repo how to run the app (command, ports, seed data, sign-in), drive it (Playwright, PTY, curl, OS automation), observe it (screenshots, logs, database) and isolate it (throwaway data folder, port or profile). Ask only what you can't find out. Fix or report broken startup first.
2. Write `verify-<app>/SKILL.md` in the repo's skills folder (default `.agents/skills/`). Its description names the app and when to use it. Give it these sections, with no placeholders:
   - **Launch**: the exact command from an empty data folder, a check that the app is usable, and teardown.
   - **Doctor**: one read-only check that the process, version, port and sign-in are right. Run it before the first drive and after any failure.
   - **Drive**: stable handles such as roles, names, data attributes and routes, never coordinates.
   - **Evidence**: where proof is saved and what counts as proof.
   - **Cleanup**: stop only what you started. Keep evidence until `ship` cleans up.
   - **Helpers**: each shipped script with its exact command.
3. Write `features/README.md` (setup, conventions, links) and one file for each of the top 3 to 5 features, with the headings `Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>` and `Gotchas`.
4. Prove it: launch, doctor, drive one feature, save evidence, stop the app and confirm the evidence is available for review.

## Audit a verification skill

Edit only the verification skill's folder, never product code.

1. Match `features/README.md` to the files beside it.
2. Read the source behind each feature file, with parallel read-only workers if you have them, and list what drifted. Check recent commits for features the map lacks.
3. Drive every feature live, one at a time, even if the source looks fine. Mark one unreachable only with the missing prerequisite and the route you tried.
4. Fix wrong descriptions and harness gaps. Report broken app behavior as a bug, and don't hide it in the docs.
5. Report `clean`, `changed` or `blocked` with the exact blocker.
