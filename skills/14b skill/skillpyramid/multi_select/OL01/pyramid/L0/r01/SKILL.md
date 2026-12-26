---
name: multi-select-ol01-r01
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Remote Access (f)** is included when `normally_remote` is true. This is confirmed by the trajectory (ID R01), where `normally_remote = true` and section `f` was added with a reward, indicating a direct link.
- **Appointment (a)** is always required for new hires, as it was added first and rewarded in this case. This aligns with the task of preparing a welcome letter, which likely involves scheduling.

**Unresolved Alternatives:**
- **Relocation Support (e)** was added despite `cross_city_move = false` and `support_requested = false`. The evidence does not rule out this inclusion, but it remains untested whether `e` is conditionally required for all new hires regardless of relocation status.
- **Training Schedule (c)** was added even though `cohort_training = false`. This may indicate a policy requiring `c` for all new roles, but the evidence does not confirm this. Alternative explanations (e.g., role-specific training) are plausible but unverified.

**Excluded Possibilities:**
- **Equipment Handover (d)** was not added despite `company_equipment = true`. The evidence rules out its necessity in this case, though further testing is needed to confirm if `d` depends on other factors (e.g., remote status). 

**Conclusion:**  
Include `f` when `normally_remote` is true and `a` for all new hires. Treat `c` and `e` as conditionally required until further evidence clarifies their triggers. Exclude `d` unless explicitly tied to equipment issuance in other contexts.
