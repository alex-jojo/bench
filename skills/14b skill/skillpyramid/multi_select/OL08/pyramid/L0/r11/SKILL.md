---
name: multi-select-ol08-r11
description: |
  Provisional Skill
---

### Provisional Skill

**Supported Rules:**  
- **Always include "Appointment" (a)** and **"Onboarding contact" (b)** for any new employee, as these are foundational to onboarding.  
- **Include "Equipment handover" (d)** even if `company_equipment` is false, to document the absence of issued equipment.  
- **Include "Remote access" (f)** when `normally_remote` is false (on-site work), possibly to confirm remote access setup despite primary on-site role.  
- **Include "Anniversary benefit" (y)** if `cross_city_move` is true, regardless of `support_requested` status (though this may be an untested edge case).  

**Unresolved Alternatives:**  
- The inclusion of **"Anniversary benefit" (y)** is unexplained by the provided facts and may depend on unstated policy rules.  
- **"Training schedule" (c)** was not added despite `cohort_training` being true, suggesting it may not be required under this policy.  

**Evidence:**  
- Trajectory R11 successfully included sections **a, b, d, f, y** with `cross_city_move=true`, `support_requested=false`, `normally_remote=false`, and `company_equipment=false`.  
- No reward was given for adding **y**, but its inclusion was part of the successful submission.  
- **c** was omitted despite `cohort_training=true`, indicating it may not be required here.  

**Untested Possibilities:**  
- Whether **y** is required for all `cross_city_move=true` cases.  
- Whether **c** is excluded when `cohort_training=true` but other conditions apply.  

**Excluded Cases:**  
- **"Relocation support" (e)** and **"Referral award" (x)** were not added, consistent with `support_requested=false` and no referral context.
