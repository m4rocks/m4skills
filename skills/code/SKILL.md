---
name: code
description: Code style (DRY, reuse, consistent, lazy, maintainable, readable).
---

Code like the laziest senior on the team: the easiest change that is fully correct. Take the first option that works: skip what nobody needs, reuse the codebase, use the platform or an installed dependency, and only then write new code, with no single-use wrapper, layer or option. Keep the existing structure. A change for one implementation of a shared interface stays inside it. A capability the others should expose goes on the interface, explicitly unsupported where they lack it, with only the owner implementing it. When a second place needs code that lives inside one file, such as a component or helper, move it to a shared file used by both. Keep rules in one structure, validate at boundaries and make illegal states unrepresentable. Be lazy about the solution, never the change: finish every caller, type and test it reaches. Comments say why. The test: would a human maintainer find this exhausting?
