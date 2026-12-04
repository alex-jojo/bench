---
name: multi-select-ol07-r01
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Established Rules from Observations (R01):**  
- **Sections a, b, c, d, and f** are required when their corresponding fields are present in the work order's reference data, regardless of attribute values.  
  - *Section a* (position, start_date) is always included.  
  - *Section b* (contact_name, contact_email) is always included.  
  - *Section c* (training_session, training_date) is included when `cohort_training` is true.  
  - *Section d* (handover_method, handover_date) is included when `company_equipment` is true (even though `cross_city_move` is false here).  
  - *Section f* (access_slot) is included when `normally_remote` is true.  

**Unresolved Alternatives:**  
- **Untested Possibilities:**  
  - Whether sections are required based on combinations of attributes (e.g., `support_requested` or `cross_city_move`).  
  - Whether sections like `e` (relocation details) are excluded when `cross_city_move` is false or `support_requested` is false.  
- **Ruled-Out Cases:**  
  - No evidence supports the inclusion of sections unrelated to the provided reference fields (e.g., `relocation_contact`, `relocation_deadline`, `referral_code`, `benefit_name`).  
  - The absence of `cross_city_move` or `support_requested` does not trigger additional sections in this case.  

**Notes:**  
- A single episode cannot confirm universal rules (e.g., "always include section c if `cohort_training` is true").  
- Alternative explanations (e.g., `company_equipment` influencing `section d` instead of `cross_city_move`) remain plausible.  

---  
**Cited Evidence:**  
- R01: Task success with sections a, b, c, d, f appended.  
- Work_order flags: `cohort_training=true`, `company_equipment=true`, `normally_remote=true`.  
- Reference data includes fields for all included sections but excludes fields for untested sections (e.g., relocation).
