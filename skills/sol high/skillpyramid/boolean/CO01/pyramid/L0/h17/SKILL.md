---
name: CO-co01-h17
description: |
  Provisional ownership skill
---

## Provisional ownership skill

For a non-Python file in the `orders` test module with `v2`, `generated`, and `models` directories, rule out `@example/payments` (H17). The default branch cannot decide this case: only two facts are false, so at least one of the three conditions contains only true facts and must match. The winning team is still unknown.

Do not generalize this to all tests or generated files. Payments could be the default, belong to a condition that was false here, or belong to a true condition that lost to an earlier match. Use contrasting paths that vary one feature at a time to distinguish these possibilities.
