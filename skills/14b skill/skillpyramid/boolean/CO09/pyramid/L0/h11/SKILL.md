---
name: CO-co09-h11
description: |
  Provisional Skill for Path Interpretation
---

### Provisional Skill for Path Interpretation

**Observations from H11:**
- The path `sdk/tests/orders/v1/custom/models/dispatch.test.ts` starts with `sdk/tests/` (fact **b** is true).
- The filename does not end with `.py` (fact **f** is false).
- The path contains a directory component `models` (fact **e** is true).
- The submitted label `@example/payments` was marked **incorrect**.

**Key Inference:**
- **Condition b** (path starts with `sdk/tests/`) maps to a team **other than** `@example/payments`. This rules out the assumption that all `sdk/tests/` paths are owned by `@example/payments`.
- The presence of `models` (fact **e**) may correlate with `@example/core` or `@example/quality`, but this requires further examples to confirm.

**Unresolved Alternatives:**
- The exact mapping of conditions (e.g., `b` alone vs. `b AND e`) to labels is ambiguous.
- No evidence yet links `models` in `sdk/tests/` to a specific team.

**Instance-Specific Guidance:**
- If a path starts with `sdk/tests/`, **do not default to** `@example/payments` unless explicitly confirmed by other conditions.
- Investigate if `models` in `sdk/tests/` consistently maps to `@example/core` or another team in future observations.
