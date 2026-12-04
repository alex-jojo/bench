---
name: CO-co05-h15
description: |
  Provisional Skill
---

### Provisional Skill

**If the path starts with `sdk/tests/` and contains any directory named `generated`, `v2`, or `models` at any depth, label it `@example/core`.**

**Supporting Evidence:**
- Trajectory ID `H15`: The path `sdk/tests/orders/v2/custom/models/dispatch.test.ts` starts with `sdk/tests/` and contains both `v2` and `models` directories. The correct label was `@example/core`.

**Unresolved Alternatives:**
- It is unclear whether paths in `sdk/tests/` without `generated`, `v2`, or `models` (e.g., `sdk/tests/orders/order.test.ts`) should be labeled `@example/quality` or another team. This example does not test that scenario.

**Instance-Specific Guidance:**
- Prioritize checking for `generated`, `v2`, or `models` in the path when evaluating `sdk/tests/` paths. If any of these directories are present, assign `@example/core`.
