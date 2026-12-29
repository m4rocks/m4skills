# Formal check

Use it for concurrency, retries, state machines, parsers and unsafe code that tests can't cover well.

- Pick the cheapest tool that answers the question: TLA+ for ordering, a code verifier for memory and data rules, or generated inputs against the real code.
- Tie each step of the model to real code, state its bounds, and show that each property fails on a broken variant.
- Record the files, bounds and commit in the repo's verify skill. After code changes, update the model first, then rerun it. Say whether a failure is a stale model or a real bug.
