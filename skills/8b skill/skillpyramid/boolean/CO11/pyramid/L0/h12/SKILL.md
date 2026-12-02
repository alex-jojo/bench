---
name: CO-co11-h12
description: |
  The observations establish that paths starting with `sdk/tests/` are assigned to `@example/core`. This is confirmed by the correct label for the given path, which satisfies condition **b**.
---

The observations establish that paths starting with `sdk/tests/` are assigned to `@example/core`. This is confirmed by the correct label for the given path, which satisfies condition **b**. 

**Skill**: If a file path begins with `sdk/tests/`, it belongs to `@example/core`. This is the first condition evaluated, overriding other potential matches. 

**Unresolved Alternative**: While paths in `sdk/tests/payments/` also match condition **a**, the priority of condition **b** ensures `@example/core` is selected. Other conditions (e.g., `generated`, `v2`, or `models`) may apply in different contexts but are secondary here. 

**Instance Guidance**: Prioritize checking if the path starts with `sdk/tests/` first. This rule is validated by the example, but further testing is needed to confirm it holds for all paths under `sdk/tests/`.
