---
name: fix
description: Fix, debug, bug, error, crash, failing, flaky, regression, trace.
---

Follow `autonomy`, `repo` and `code`. Reproduce with a command that goes red on the exact symptom. Fix the core problem, the first wrong decision, never a patch where it surfaced. When it sits in shared code, grep its callers and fix it there once. After two failed fixes, test their shared premise. Add a test per `test`, only if it calls for one. Done is that repro green, proven per `verify`.
