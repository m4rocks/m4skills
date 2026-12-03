---
name: tidy
description: Tidy, clean up, polish, simplify a diff/PR, or address review comments.
---

Follow `repo` and `code`. Touch only the named diff and the code a copy in it was taken from. Cut what-comments, debris, dead guards, one-caller wrappers and reimplemented helpers, and merge near-copies into one shared piece. Anything that changes behavior becomes a finding. Fix a finding only when it has a concrete failing case.
