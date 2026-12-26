---
name: multi-select-ol05-r18
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Section "d" (Equipment handover)** is required when `company_equipment` is true (confirmed in this case).  
- **Section "f" (Remote access)** is required when `normally_remote` is true (confirmed here).  
- **Section "a" (Appointment)** is likely always required for new hires (added in the trajectory and rewarded).  
- **Section "e" (Relocation support)** is **not** required when `support_requested` is false (added here but should be excluded).  
- **Sections "x" (Referral award)** and **"y" (Anniversary benefit)** are unrelated to the provided facts and should not be included.  
- **Section "b" (Onboarding contact)** may be required but was **untested** in this case (not added, leading to task failure).  

**Unresolved Alternatives:**  
- The inclusion of **"c" (Training schedule)** when `cohort_training` is false may depend on other unmentioned policies.  
- The exclusion of **"b" (Onboarding contact)** could be a missing requirement, but this case does not confirm its necessity.  

**Evidence:**  
- Trajectory IDs: `R18` (task failed due to missing/extraneous sections).  
- Observations: Adding "e", "x", and "y" were rewarded but contradicted the facts. "b" was never tested.  

**Conclusion:**  
Always include **a, d, f**. Avoid **e, x, y**. Test **b** in future cases. Do not assume "c" is required without explicit policy.
