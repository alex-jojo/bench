---
name: multi-select-ol02-r13
description: |
  Skill: Onboarding Section Selection Based on Employee Attributes
---

### Skill: Onboarding Section Selection Based on Employee Attributes

**Supported Rules:**
- **Appointment (a)** is always required for onboarding, regardless of employee attributes (observed in R13).
- **Training schedule (c)** is included even when `cohort_training` is false (R13: added despite `cohort_training: false`).
- **Remote access (f)** is added when `company_equipment: true`, irrespective of `normally_remote` (R13: included with `normally_remote: false` and `company_equipment: true`).
- **Referral award (x)** and **Anniversary benefit (y)** are included as standard onboarding components, even when not directly tied to the employee's facts (R13: added despite no explicit policy linkage).

**Unresolved Alternatives:**
- **Relocation support (e)** was not added despite `cross_city_move: true` and `support_requested: true`. This may indicate that the policy does not require `e` in this context, or that it was omitted due to an untested possibility (e.g., `e` might be optional or covered by another section).
- **Equipment handover (d)** was not added despite `company_equipment: true`. This could suggest that `d` is not required here, or that the policy allows `f` (Remote access) to substitute for it (untested).

**Excluded Cases:**
- **Onboarding contact (b)** and **Relocation support (e)** were not included in R13. The evidence does not rule out their necessity, but the task success implies they are not required in this configuration.

**Observations:**
- R13's success confirms that the draft `[a, c, f, x, y]` is valid for the given facts. However, this does not establish universal rules (e.g., `x` and `y` may be optional in other cases). Alternative explanations (e.g., `d` being redundant with `f`) remain unresolved.
