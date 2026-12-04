---
name: multi-select-ol11-r07
description: |
  Provisional Skill for Onboarding Letter Sections
---

### Provisional Skill for Onboarding Letter Sections

**Rule:**  
- **Section 'a'** is required when `company_equipment` is **true** (as seen in trajectory R07, where `company_equipment: true` and section 'a' was included).  
- **Section 'b'** is required when `support_requested` is **true** (trajectory R07 had `support_requested: true` and section 'b' was included).  
- **Section 'd'** is required when `handover_method` is specified (trajectory R07 included section 'd' with `handover_method: "courier delivery"`).  

**Observations:**  
- The draft in R07 included sections **a, b, d** with correct fields, but **duplicate section 'a'** caused a failure (as duplicates are invalid per policy).  
- The `task_success` was **false** despite correct sections, likely due to the duplicate and/or missing sections (e.g., no section for `benefit_name` or `referral_code` in the reference data).  

**Unresolved Alternatives:**  
- **Untested:** Whether sections for `relocation_contact` (e.g., section 'e') are required when `support_requested` is true (trajectory R07 included `relocation_contact` but did not write a section for it).  
- **Evidence Rules Out:** Sections unrelated to `company_equipment`, `support_requested`, or `handover_method` (e.g., sections for `normally_remote` or `cross_city_move` being false) are not required here.  

**Conclusion:**  
Include sections **a, b, d** when their corresponding attributes/fields are present. Avoid duplicates. Further testing is needed to confirm if additional sections (e.g., for benefits) are required.  

**Cited Trajectory:** R07 (sections a, b, d included; duplicate a caused failure).
