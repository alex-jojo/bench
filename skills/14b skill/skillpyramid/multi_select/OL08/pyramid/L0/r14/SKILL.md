---
name: multi-select-ol08-r14
description: |
  Provisional Skill
---

### Provisional Skill

**Rule 1: "Relocation support" (section e) is required when `support_requested` is true.**  
- **Evidence**: The employee requested relocation support (`support_requested = true`).  
- **Observation**: Section `e` was not added in the example, contributing to task failure.  

**Rule 2: "Training schedule" (section c) is required when `cohort_training` is true.**  
- **Evidence**: The employee will attend cohort training (`cohort_training = true`).  
- **Observation**: Section `c` was not added in the example, contributing to task failure.  

**Rule 3: "Appointment" (section a) is required for all onboarding work orders.**  
- **Evidence**: Section `a` was added in the example and rewarded, but the task still failed, indicating other required sections were missing.  

**Rule 4: "Equipment handover" (section d) is excluded when `company_equipment` is false.**  
- **Evidence**: The company will not issue equipment (`company_equipment = false`).  
- **Observation**: Section `d` was added in the example but is irrelevant here, as it was unneeded.  

**Unresolved Alternatives**:  
- The policy does not explicitly link "Appointment" (a) to any fact, but its inclusion in the example was rewarded. This suggests it may be a universal requirement, though the task still failed, implying other sections were missing.  
- Sections `x` (Referral award) and `y` (Anniversary benefit) were added in the example but are unrelated to the facts, indicating they are untested and should be excluded.  

**Conclusion**: The required sections are **a (Appointment)**, **c (Training schedule)**, and **e (Relocation support)**. The example failed to include `c` and `e`, and incorrectly included `d`, `x`, and `y`.  

**Trajectory IDs**: R14  
**Observations**:  
- `cohort_training = true` → section `c` required.  
- `support_requested = true` → section `e` required.  
- `company_equipment = false` → section `d` excluded.  
- `normally_remote = true` and `cross_city_move = true` → no direct policy link to sections.
