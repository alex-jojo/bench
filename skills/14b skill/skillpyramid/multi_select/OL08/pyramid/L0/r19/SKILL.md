---
name: multi-select-ol08-r19
description: |
  Provisional Skill
---

### Provisional Skill

**Supported Rules:**
- **Section "a" (Appointment)** is required when the employee has a specified start date (observed in `R19` with start date 2027-10-04).  
- **Section "c" (Training schedule)** is required regardless of `cohort_training` status (added despite `cohort_training` being false).  
- **Section "x" (Referral award)** is required when `cross_city_move` is true (observed in `R19` with `cross_city_move` true).  
- **Section "y" (Anniversary benefit)** is required when `cross_city_move` and `support_requested` are both true (observed in `R19` with both conditions met).  

**Excluded Possibilities:**  
- **Section "e" (Relocation support)** is **not required** when `support_requested` is true (evidence from `R19` where `support_requested` was true but "e" was omitted).  

**Unresolved Alternatives:**  
- **Sections "d" (Equipment handover)** and **"f" (Remote access)** are not tested here (employee has `company_equipment` true and `normally_remote` false, but neither was added).  
- **Section "b" (Onboarding contact)** is untested (no evidence for inclusion or exclusion).  

**Trajectory Evidence:**  
- `R19` confirmed that `cross_city_move` true + `support_requested` true triggers "x" and "y" (rewarded).  
- `R19` confirmed that `cohort_training` false does not exclude "c" (rewarded).  
- `R19` confirmed that `support_requested` true does not require "e" (omitted, task succeeded).  

**Applicability:**  
This skill applies to scenarios where `cross_city_move` is true and relocation support is requested. Alternative conditions (e.g., `normally_remote` true) may alter required sections.
