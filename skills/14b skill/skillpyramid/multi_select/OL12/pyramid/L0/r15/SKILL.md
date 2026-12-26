---
name: multi-select-ol12-r15
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- **Appointment (a)** is always required for new employees, regardless of other factors.  
- **Equipment handover (d)** is required even when `company_equipment` is false (e.g., in this case, the employee does not receive equipment, but the handover section is still included).  
- **Referral award (x)** is required when the employee attends cohort training (`cohort_training` is true).  

**Applicability:**  
- The inclusion of **a** (Appointment) aligns with the universal requirement for new hires.  
- **d** (Equipment handover) is added despite `company_equipment` being false, suggesting it may be a fixed requirement unrelated to equipment issuance.  
- **x** (Referral award) is triggered by `cohort_training` being true, though the policy explicitly warns against assuming this linkage from section names.  

**Unresolved Alternatives:**  
- **Relocation support (e)** is not included here, despite `support_requested` being true. This may indicate that `cross_city_move` (false in this case) is a stricter condition for `e`, or that `support_requested` alone is insufficient.  
- **Remote access (f)** and **Anniversary benefit (y)** are not tested in this trajectory and remain unclassified.  

**Evidence from Trajectory R15:**  
- Sections **a**, **d**, and **x** were added and submitted successfully.  
- The absence of **e** (Relocation support) despite `support_requested` being true suggests it is not required without `cross_city_move` being true.  
- The inclusion of **d** (Equipment handover) despite `company_equipment` being false implies it is not conditionally tied to that fact.  

**Conclusion:**  
This instance establishes fixed requirements for **a** and **d**, and a conditional link between **x** and `cohort_training`. Other sections require further testing to resolve ambiguity.
