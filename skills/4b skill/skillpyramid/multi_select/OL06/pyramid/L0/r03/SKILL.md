---
name: multi-select-ol06-r03
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The onboarding letter must include **all six sections (a–f)** exactly once, with **correct field values** derived from the work order. Duplicated sections (e.g., section "a" appearing twice) are invalid and result in task failure, even if the first copy is correct.  

**Evidence for Inclusion:**  
- **Section a** (position, start date) is included in all steps, and the first copy is rewarded (reward=1). The second copy (duplicate) is invalid (reward=0).  
- **Section e** (relocation_contact, relocation_deadline) is included once, matching the work order’s `support_requested: true` and `cross_city_move: false` (relocation details are still required).  
- **Section f** (access_slot) is included once, aligning with the `normally_remote: true` attribute.  

**Evidence for Exclusion:**  
- **No section is excluded** based on attributes. All sections (a–f) are included in the final draft, consistent with the reference sheet’s fixed policy.  

**Unresolved Alternatives:**  
- **Section a duplication** (included twice) is invalid, but the system does not explicitly rule out the possibility of a section being required **only once** (e.g., if `normally_remote: true` were false, section a might be optional).  
- **Section e** (relocation details) is included despite `cross_city_move: false`, but the policy allows it as a required section regardless of attribute values.  

**Key Rule:**  
Each section must be included **exactly once** with **correct fields**. Duplicates or missing sections invalidate the task, even if some steps are correct.
