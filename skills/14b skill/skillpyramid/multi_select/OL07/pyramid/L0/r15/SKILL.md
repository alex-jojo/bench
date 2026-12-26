---
name: multi-select-ol07-r15
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Appointment (a)** and **Onboarding contact (b)** are always required for any new employee, regardless of conditions.
- **Remote access (f)** is required when `normally_remote` is **true** (employee usually works remotely).
- **Relocation support (e)** is only required if `support_requested` is **true** (employee requested relocation support). Here, it is **false**, so **e is excluded**.
- **Training schedule (c)** is required only if `cohort_training` is **true**. Since it is **false**, **c is excluded**.
- **Equipment handover (d)** is required only if `company_equipment` is **true**. Since it is **false**, **d is excluded**.
- **Referral award (x)** and **Anniversary benefit (y)** are unrelated to the provided facts and are **never required** in this context.

**Unresolved Alternatives:**
- The policy for **Training schedule (c)** and **Equipment handover (d)** may depend on other unmentioned factors (e.g., role-specific requirements). However, the evidence here explicitly rules out their inclusion.
- **Remote access (f)** was not added in the example, but the trajectory shows no evidence to exclude it. This omission likely caused the task failure.

**Citations:**
- Trajectory `R15` shows incorrect inclusion of `c`, `d`, `e`, `x`, and `y` despite `cohort_training`, `company_equipment`, and `support_requested` being **false**.
- The correct sections should be **a, b, f** based on `normally_remote = true`.
