---
name: CO-co02-h17
description: |
  Skill: Path Analysis for Team Assignment
---

### Skill: Path Analysis for Team Assignment

**Observations from H17:**
- Path: `sdk/src/payments/v2/custom/models/refund.py` satisfies **a** (payments directory), **d** (v2), **e** (models), and **f** (.py).
- Correct label: `@example/core`.

**Rule Derivation:**
1. **Condition 1:** If a path contains **both `v2` (d)** and **`models` (e)** directories → assign to `@example/core`.
   - Example: H17's path meets this condition, overriding the presence of `payments` (a).
2. **Condition 2:** If the path is in `payments` (a) and ends with `.py` (f) → assign to `@example/payments`.
3. **Condition 3:** If the path starts with `sdk/tests/` (b) or includes `generated` (c) → assign to `@example/quality`.
4. **Default:** If none of the above apply → `@example/sdk-tooling`.

**Unresolved Alternatives:**
- The role of **c** (`generated`) is untested in this instance but must appear in one of the conditions (per the task structure).
- The interaction between `payments` (a) and `v2/models` (d/e) remains a priority in the hierarchy.
