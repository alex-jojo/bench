---
name: multi-select-ol03-r10
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Established Inclusions (Evidence from R10):**  
- **Section `a` (Position/Start Date)** is required when the work order includes `position` and `start_date` fields.  
- **Section `b` (Contact Info)** is required when `contact_name` and `contact_email` are provided.  
- **Section `c` (Training Details)** is required if `cohort_training` is **true** (observed in R10 with `training_session` and `training_date` fields).  

**Excluded Possibilities (Evidence from R10):**  
- Sections related to **relocation support** (e.g., handover method, relocation contact) are **not included** when `support_requested` is **false**, despite `cross_city_move` being **true**.  

**Unresolved Alternatives:**  
- It is **untested** whether `cross_city_move` alone (without `support_requested`) would require relocation-related sections.  
- The policy for sections unrelated to training, equipment, or remote work remains **unspecified** in this trajectory.  

**Applicability:**  
This skill applies to work orders where `cohort_training` is **true** and `support_requested` is **false**, as in R10. Other conditions (e.g., `company_equipment`, `normally_remote`) are not addressed here but may influence section inclusion in other cases.
