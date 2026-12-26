---
name: multi-select-ol08-r02
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Established Rules:**  
1. **Appointment (a)** is required for all new hires, as evidenced by the inclusion of the start date in the request (trajectory ID R02).  
2. **Referral award (x)** is triggered when both `cross_city_move` and `support_requested` are true (observed in R02, where the employee moved from another city and requested relocation support).  

**Untested Possibilities:**  
- **Training schedule (c)** was added despite `cohort_training` being false. This suggests the section may be required regardless of cohort training status, but this remains unconfirmed.  
- **Equipment handover (d)** was included even though `company_equipment` is false. This contradicts the expectation that equipment-related sections depend on `company_equipment`, but the policy may allow exceptions (e.g., for remote work setup).  

**Excluded Alternatives:**  
- **Relocation support (e)** was not added, consistent with the absence of explicit relocation details beyond the request for support (though this may not be a strict rule).  
- **Remote access (f)** was omitted, aligning with the employee’s `normally_remote` status, but no direct policy link was tested.  

**Unresolved Cases:**  
- The inclusion of **Training schedule (c)** and **Equipment handover (d)** under conflicting facts (e.g., `cohort_training` = false, `company_equipment` = false) requires further validation to confirm if these are policy exceptions or errors.  

**Citations:**  
- Trajectory R02: `cross_city_move` = true, `support_requested` = true → added `x`.  
- Trajectory R02: `company_equipment` = false → added `d` (untested).
