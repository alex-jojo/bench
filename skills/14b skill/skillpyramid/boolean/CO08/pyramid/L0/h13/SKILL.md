---
name: CO-co08-h13
description: |
  Skill: Path Analysis for Team Assignment
---

### Skill: Path Analysis for Team Assignment

**Observations from H13:**
- The path `sdk/tests/payments/v2/custom/models/refund.test.ts` starts with `sdk/tests/` (condition **b** is true).
- The directory immediately after `sdk/tests/` is `payments` (condition **a** is also true).
- The filename ends with `.test.ts`, not `.py` (condition **f** is false).
- The path includes `v2` and `models` directories (conditions **d** and **e** are true, but not relevant here).

**Key Rule:**
- **Condition a** takes precedence over **b**. Since the path is under `sdk/tests/payments/`, the module is `payments`, and the team is **@example/payments**.

**Why the submission was incorrect:**
- The user assumed **@example/sdk-tooling** due to the presence of `v2` and `models`, but these directories do not override the module determined by **a**. The correct team is **@example/payments**.

**Unresolved Alternatives:**
- If a path includes `generated` (condition **c**), it might suggest **@example/core**, but this case does not apply here.

**Guidance:**
- Always prioritize **condition a** (module from `payments` directory) over **b** (tests directory) when both are true.
- Avoid assuming **@example/sdk-tooling** based on `v2`/`models` unless **c** or **f** are explicitly true.
