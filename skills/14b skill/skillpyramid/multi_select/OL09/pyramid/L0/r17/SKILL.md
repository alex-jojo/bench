---
name: multi-select-ol09-r17
description: |
  Skill: Section Selection Based on Onboarding Facts
---

### Skill: Section Selection Based on Onboarding Facts

**Supported Rules:**
- **Relocation support (e)** is required if `support_requested` is true (observed in this case).
- **Equipment handover (d)** is required if `company_equipment` is true (observed here).
- **Appointment (a)** and **Onboarding contact (b)** are always required for new hires.
- **Training schedule (c)** is not required if `cohort_training` is false (observed here).
- **Remote access (f)**, **Referral award (x)**, and **Anniversary benefit (y)** are unrelated to the provided facts and should be excluded.

**Unresolved Cases:**
- The policy does not clarify whether **Training schedule (c)** is mandatory when `cohort_training` is false. This case includes `c` but the task failed, suggesting it may be unnecessary.

**Evidence:**
- This episode (ID: R17) included `support_requested = true` and `company_equipment = true`, requiring `e` and `d`.
- The draft omitted `d` and `e` but included `x` and `y`, which are unrelated to the facts.
- Task failure indicates that `d` and `e` were missing, while `x` and `y` were incorrectly added.
