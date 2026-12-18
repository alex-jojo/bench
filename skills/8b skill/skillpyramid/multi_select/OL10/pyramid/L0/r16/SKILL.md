---
name: multi-select-ol10-r16
description: |
  **Skill:**
---

**Skill:**  
When `cohort_training` is true, include section **c** ("Training schedule"). When `company_equipment` is true, include section **d** ("Equipment handover"). Exclude section **e** ("Relocation support") if `support_requested` is false. Sections **x** ("Referral award") and **y** ("Anniversary benefit") are not required unless explicitly tied to the employee's status (e.g., tenure, referrals).  

**Evidence:**  
- **c** was not added in the trajectory but is required by `cohort_training` being true.  
- **d** was omitted, but `company_equipment` is true, making it necessary.  
- **e** was not added, aligning with `support_requested` being false.  
- **x** and **y** were added but are unrelated to the facts (no referral or anniversary context).  

**Unresolved:**  
The trajectory’s inclusion of **x** and **y** may stem from ambiguous policies, but the evidence rules out their necessity here. A future case with referrals or anniversaries might require them.  

**Trajectory ID:** R16  
**Observations:**  
- Adding **c** and **d** would have resolved the task failure.  
- **x** and **y** were rewarded but are not mandated by the given facts.
