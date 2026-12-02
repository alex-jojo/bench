---
name: multi-select-ol05-r13
description: |
  **Skill: Onboarding Letter Section Inclusion Rules**
---

**Skill: Onboarding Letter Section Inclusion Rules**  
**Applicability:** Based on employee attributes (`cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`).  
**Supported Rules:**  
1. **Section "a" (Position/Start Date):** Always required.  
   - *Evidence:* Included in all successful attempts (trajectory R13).  
2. **Section "b" (Contact Details):** Always required.  
   - *Evidence:* Included in all successful attempts (trajectory R13).  
3. **Section "d" (Handover Details):** Required if `company_equipment` is true **and** `support_requested` is true.  
   - *Evidence:* Trajectory R13 includes "d" when both flags are true.  
4. **Section "y" (Benefit Name):** Unresolved.  
   - *Evidence:* Included in R13 but marked as incorrect (`reward: 0`). May depend on untested conditions (e.g., `normally_remote` or `relocation_support`).  
**Excluded Possibility:** Section "y" is not required when `company_equipment` and `support_requested` are true.  
**Unresolved Alternative:** Section "y" might require additional attributes (e.g., `normally_remote` or `relocation_deadline`) not fully evaluated in this case.  
**Trajectory Reference:** R13 (failed due to incorrect inclusion of "y").
