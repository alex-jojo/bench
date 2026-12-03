---
name: CO-co01-h05
description: |
  SDK ownership: provisional guidance
---

## SDK ownership: provisional guidance

Use `@example/core` for paths with the same fact pattern as **H05**: a non-payments test path under `models`, with a `.py` filename and no `generated` or `v2` directory.

H05 rules out a non-core rule winning on that pattern, but it does not identify the winning condition. A core rule could match first (for example, a tests rule), or core could be the default if every condition requires a fact absent from H05. A later non-core rule could also match without winning. Don’t generalize to all tests, models, or Python files; paths with a different fact pattern remain untested.
