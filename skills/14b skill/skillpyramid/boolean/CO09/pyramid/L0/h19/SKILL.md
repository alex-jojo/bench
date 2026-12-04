---
name: CO-co09-h19
description: |
  Skill: Determining Team Ownership Based on Path Structure
---

### Skill: Determining Team Ownership Based on Path Structure

**Observations from Trajectory H19:**
- The file path `sdk/src/orders/v2/custom/models/dispatch.py` contains:
  - `v2` (fact **d**)
  - `models` (fact **e**)
  - Ends with `.py` (fact **f**)
  - Does **not** contain `generated` (fact **c** is false)
  - Is **not** under `payments` (fact **a** is false)
  - Is **not** in `sdk/tests/` (fact **b** is false)

**Key Rule:**
- **Condition 3** requires **all** of `generated`, `v2`, and `models` (facts **c**, **d**, **e**) **and** the file ends with `.py` (fact **f**) to assign `@example/sdk-tooling`.
- Since **c** is false (no `generated`), **Condition 3** fails.
- **Conditions 1** (a) and **2** (b) are also false.
- Thus, the **default** `@example/core` is used.

**Unresolved Alternatives:**
- If `generated` were present (fact **c** true), **Condition 3** would trigger `@example/sdk-tooling`.
- If the file were under `payments` (fact **a** true), it would trigger `@example/payments`.

**Instance-Specific Guidance:**
- For files in `sdk/src/` or `sdk/tests/`:
  - If under `payments`, assign to `@example/payments`.
  - If in `sdk/tests/`, assign to `@example/quality`.
  - If `generated`, `v2`, and `models` are all present **and** the file is `.py`, assign to `@example/sdk-tooling`.
  - Otherwise, default to `@example/core`.
