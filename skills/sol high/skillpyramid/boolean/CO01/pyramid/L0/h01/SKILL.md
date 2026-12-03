---
name: CO-co01-h01
description: |
  Provisional ownership skill
---

## Provisional ownership skill

For a Payments source `.py` file with both `v2` and `generated` directories but no `models` directory, rule out `@example/core`. **H01** establishes that exclusion for this exact fact pattern; it does not identify which of the other teams owns it.

At least one condition must fire for this pattern: only two facts are false, so at least one of the three disjoint positive conditions contains only true facts. `@example/core` could still be the default, belong to a condition that is false here, or belong to a true condition that loses to an earlier match. Do not carry the exclusion over to a different fact pattern without further evidence.
