---
name: multi-select-ol10-r20
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (Trajectory R20):**  
- Sections **a**, **b**, and **c** were included in the draft.  
  - **Section a** (position, start date) was written unconditionally.  
  - **Section b** (contact name, email) was written despite `cross_city_move: false` and `support_requested: true` (no evidence of exclusion).  
  - **Section c** (training session, date) was included because `cohort_training: true`.  

**Evidence-Based Rules:**  
1. **Section c** is required **if `cohort_training: true`** (Trajectory R20).  
2. **Sections a and b** appear to be **always required**, as no conditions in the flags explicitly exclude them (though this requires further testing).  

**Unresolved Alternatives:**  
- **Section b** might be tied to `support_requested: true` (as relocation support was requested), but the trajectory does not confirm this.  
- **Other sections** (e.g., relocation, equipment) were not included here, but their exclusion cannot yet be generalized (e.g., `company_equipment: false` may or may not trigger their omission).  

**Untested Possibilities:**  
- Whether **sections a/b** are required even when `normally_remote: true` or `cross_city_move: true`.  
- Whether **relocation-related sections** are required when `support_requested: true` but `cross_city_move: false`.  

**Conclusion:**  
Use **section c** when `cohort_training: true`. Treat **sections a and b** as required unless contradicted by new evidence. Reserve judgment on other sections until additional trajectories clarify their conditions.
