---
name: multi-select-ol07-r06
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- **Section "a" (Appointment)** is required when **support_requested** is true (relocation support requested) and **cross_city_move** is true (employee moving from another city).  
- **Section "c" (Training schedule)** is required when **normally_remote** is true (employee works remotely) and **cohort_training** is false (no cohort training attendance).  
- **Section "d" (Equipment handover)** is required regardless of **company_equipment** status (even if equipment is not issued).  
- **Section "x" (Referral award)** is required when **cross_city_move** is true (employee relocating from another city).  

**Applicability:**  
The trajectory confirms that under the given conditions (cross_city_move = true, support_requested = true, company_equipment = false, normally_remote = true, cohort_training = false), sections **a, c, d, x** are required. These selections align with the policy’s fixed rules, even if some (e.g., "d") seem counterintuitive.  

**Unresolved Alternatives:**  
- **Section "e" (Relocation support)** was not tested in this case, though **support_requested** is true. The evidence does not confirm whether it is required or excluded.  
- **Sections "b" (Onboarding contact), "f" (Remote access), "y" (Anniversary benefit)** were not added, but their exclusion is not confirmed by the evidence.  

**Cited Trajectory:**  
- IDs: R06  
- Observations: Task success with draft [a, c, d, x], confirming these sections are valid under the given facts.  

**Note:** A single example cannot establish universal rules. Always verify against policy and facts for new cases.
