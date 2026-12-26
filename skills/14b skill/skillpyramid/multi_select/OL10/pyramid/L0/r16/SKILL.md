---
name: multi-select-ol10-r16
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Add "c" (Training schedule)** when `cohort_training` is true.  
- **Add "d" (Equipment handover)** when `company_equipment` is true.  
- **Exclude "e" (Relocation support)** when `support_requested` is false.  
- **Exclude "x" (Referral award)** and **"y" (Anniversary benefit)** unless explicitly stated in the request.  

**Observations from Trajectory R16:**  
- `cohort_training` = true → Section **c** is required (not added in the example, leading to task failure).  
- `company_equipment` = true → Section **d** is required (not added in the example).  
- `support_requested` = false → Section **e** is excluded (correctly not added).  
- Sections **x** and **y** were added but are unrelated to the facts (untested possibility, not ruled out by evidence).  

**Unresolved Alternatives:**  
- The policy does not clarify whether "a" (Appointment) or "b" (Onboarding contact) are universally required. Their inclusion may depend on other unspecified factors.  

**Citations:**  
- Trajectory R16: `cohort_training` and `company_equipment` were true but sections **c** and **d** were omitted.  
- Task failure occurred due to missing required sections **c** and **d**.
