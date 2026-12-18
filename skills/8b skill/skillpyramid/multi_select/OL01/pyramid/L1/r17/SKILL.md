---
name: multi-select-ol01-r17
description: |
  Onboarding Section Selection Based on Employee Attributes with Appointment Scheduling
---

**Skill: Onboarding Section Selection Based on Employee Attributes with Appointment Scheduling**

**Supported Rules:**  
1. [reuse skill: appointment-scheduling | when: onboarding required | provides: appointment scheduling]  
2. **Training schedule (c)** is required if the employee is moving from another city (`cross_city_move = true`), regardless of cohort training attendance.  
3. **Remote access (f)** is required if company equipment is issued (`company_equipment = true`) and the employee is relocating.  
4. **Referral award (x)** and **Anniversary benefit (y)** are included by default in all onboarding workflows, as no explicit exclusion rules exist in the policy.  

**Applicability:**  
- **Excluded:** Section **e (Relocation support)** is not added because the employee did not request support (`support_requested = false`).  
- **Unresolved Alternatives:**  
  - **Referral award (x)** and **Anniversary benefit (y)** could depend on tenure or other factors not specified in the facts, but the evidence shows they were included in the successful submission.  
  - **Training schedule (c)** might be redundant if cohort training is skipped, but the policy allows it as a standalone requirement for relocating employees.  

**Trajectory Evidence:**  
- Sections `c`, `f`, `x`, and `y` were rewarded (reward = 1) and included in the final draft.  
- The submission succeeded (`task_success = true`), confirming these sections are required under the given conditions.  

**Untested Possibility:**  
- The inclusion of `x` and `y` might depend on unobserved factors (e.g., employee eligibility for anniversary benefits). However, the policy does not rule out their inclusion in this case.
