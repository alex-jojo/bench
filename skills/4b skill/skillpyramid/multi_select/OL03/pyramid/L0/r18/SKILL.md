---
name: multi-select-ol03-r18
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The inclusion of sections in the onboarding letter is determined by the work order flags and reference data. Sections are added based on specific attributes:  
- **Cohort Training (true):** The training section (`c`) is included with fields like `training_session` and `training_date`.  
- **Support Requested (true):** The relocation section (`e`) is included with fields like `relocation_contact` and `relocation_deadline`, even if `cross_city_move` is false.  
- **Always Required:** Sections like `a` (position, start date) and `b` (contact name, email) are always included, regardless of flags.  

**Evidence for Rules:**  
- The `training_session` and `training_date` (section `c`) are included because `cohort_training` is true.  
- The `relocation_contact` and `relocation_deadline` (section `e`) are included despite `cross_city_move` being false, as `support_requested` is true.  
- Sections `a` and `b` are always required, as their fields match the reference data regardless of flags.  

**Unresolved Alternatives:**  
- **Company Equipment (true):** No section in the final draft corresponds to `company_equipment`, suggesting it may not be a required attribute for this policy. However, the reference sheet includes all sections, so this remains untested.  
- **Normally Remote (false):** The employee’s on-site work status does not directly influence section inclusion, as no sections depend on this flag.  

**Preserved Alternatives:**  
- The absence of a section for `company_equipment` (true) could imply it is not required under this policy, but the reference sheet’s completeness means this cannot be definitively ruled out.  
- The inclusion of relocation details (`relocation_contact`, `relocation_deadline`) when `cross_city_move` is false may depend on `support_requested` rather than physical movement.  

**Trajectory ID:** R18  
**Observations:** All sections in the final draft match the reference data, confirming correct inclusion based on flags. The submission succeeded (`task_success`: true).
