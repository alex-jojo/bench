---
name: multi-select-ol05-r02
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The onboarding letter must include sections based on the employee’s attributes. The observations confirm that **sections related to training (e.g., `training_session`, `training_date`)** and **relocation (e.g., `relocation_contact`, `relocation_deadline`)** are required when `cohort_training` and `support_requested` are true. The draft omitted these sections, leading to task failure.  

**Supported Rules:**  
- **Training Section (e.g., `c`):** Required when `cohort_training` is true (observed as `true`). The reference data includes `training_session` and `training_date`, which were not included in the final draft.  
- **Relocation Section (e.g., `e`):** Required when `support_requested` is true (observed as `true`). The reference data includes `relocation_contact` and `relocation_deadline`, which were not added.  

**Evidence Rules Out:**  
- **Company Equipment Section (e.g., `g`):** Not required, as `company_equipment` is true but no section in the reference explicitly ties this flag to a required section. The draft included no section for equipment.  
- **Cross-City Move Section (e.g., `h`):** Not required, as `cross_city_move` is false, and the reference does not list a section tied to this flag.  

**Unresolved Alternatives:**  
- The reference includes `benefit_name` (e.g., `museum pass`), but no section in the draft or reference explicitly links this to the flags. It remains unclear if this field should be included.  
- The `access_slot` (section `f`) was added, but its relevance to the flags (`normally_remote` is false) is untested.  

**Conclusion:**  
The draft failed because required sections for training and relocation were omitted. The policy mandates including sections based on flags, but the trajectory did not include all necessary sections, leaving unresolved gaps in the skill’s application.
