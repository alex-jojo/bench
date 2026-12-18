---
name: multi-select-ol06-r14
description: |
  Skill: Onboarding Section Selection Based on Employee Attributes
---

### Skill: Onboarding Section Selection Based on Employee Attributes

**Supported Rules:**  
1. **Appointment (a)** is required for all onboarding processes.  
2. **Training schedule (c)** is required if `cohort_training` is true.  
3. **Relocation support (e)** is required if `support_requested` is true.  
4. **Remote access (f)** is required if `normally_remote` is true.  

**Unresolved Alternatives:**  
- **Equipment handover (d)**: The evidence (`company_equipment` is false) suggests it is not required, but the trajectory included it and received a reward. This indicates ambiguity in policy for this section.  
- **Referral award (x)** and **Anniversary benefit (y)**: These were added without explicit justification from the facts, representing untested possibilities.  

**Evidence Cited:**  
- `cohort_training` = true → includes **c**.  
- `support_requested` = true → includes **e**.  
- `normally_remote` = true → includes **f**.  
- `company_equipment` = false → **d** is likely unnecessary, but the trajectory included it.  

**Outcome:**  
The trajectory included **a, c, d, e, f, x, y**, but the task failed (`task_success` = false). This suggests **d, x, y** may not be required, while **a, c, e, f** are essential. The policy for **d** remains unresolved.  

**Trajectory Reference:**  
- Step 3 (add **d**) was rewarded, but the final outcome indicates it may not be mandatory.  
- Steps 6–7 (add **x** and **y**) were rewarded but lack direct fact support.  

**Conclusion:**  
The correct sections depend on confirmed facts, but **d, x, y** remain untested. Prioritize **a, c, e, f** for reliability.
