---
name: multi-select-ol06-r14
description: |
  Provisional Skill for Onboarding Section Selection with Universal Appointment Requirement
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Relocation support (e)** is required when `support_requested` is true (observed in this case).
- **Remote access (f)** is required when `normally_remote` is true (observed here).
- **Training schedule (c)** is required when `cohort_training` is true (observed here).
- [reuse skill: universal-appointment-requirement | when: any onboarding task | provides: unconditional inclusion of Appointment (a)]

**Excluded Cases:**
- **Equipment handover (d)** is **not required** when `company_equipment` is false (as in this case). Its inclusion in the draft was rewarded, suggesting a policy conflict or incomplete rule application.
- **Referral award (x)** and **Anniversary benefit (y)** are **not triggered** by any of the five defined facts. Their inclusion in the draft led to task failure, indicating they are **not required** here.

**Unresolved Alternatives:**
- The policy may allow **Equipment handover (d)** even when `company_equipment` is false (e.g., for non-company equipment). This requires further testing.
- The inclusion of **Appointment (a)** might depend on other unobserved factors (e.g., role-specific requirements), but it was rewarded here.

**Citations:**
- Trajectory IDs: `R14`
- Observations: `d` was rewarded despite `company_equipment` being false; `x` and `y` were rewarded but unrelated to the facts. Task failure occurred due to inclusion of unrequired sections.
