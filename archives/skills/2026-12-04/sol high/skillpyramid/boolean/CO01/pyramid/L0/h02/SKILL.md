---
name: CO-co01-h02
description: |
  Provisional ownership skill
---

## Provisional ownership skill

Use `@example/core` for paths that match **H02**’s fact pattern: payments source files with both `v2` and `generated` directories, no `models` directory, and a filename that does not end in `.py`.

H02 rules out a top-priority rule that sends every payments path to `@example/payments`. It does not rule out a payments rule with an additional requirement or one that is overridden by an earlier match. `@example/core` could come from any of the three rule positions or from the default. If it came from a rule, that rule must be able to match without tests, `models`, or a `.py` suffix. Treat changes to any of the six facts as untested.
