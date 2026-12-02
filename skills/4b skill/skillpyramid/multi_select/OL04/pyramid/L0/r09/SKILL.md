---
name: multi-select-ol04-r09
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules  
**Supported Rules:**  
- **Section `a` (Position/Start Date):** Always required. The `position` and `start_date` fields are explicitly provided in the work order and are part of the reference data, so this section is included.  
- **Section `b` (Contact Info):** Always required. The `contact_name` and `contact_email` fields are explicitly provided, and the reference data includes them, so this section is included.  
- **Section `c` (Training):** Required when `cohort_training` is true. The `training_session` and `training_date` fields are explicitly provided, and `cohort_training` is true, so this section is included.  
- **Section `e` (Relocation):** Required when `cross_city_move` is true. The `relocation_contact` and `relocation_deadline` fields are explicitly provided, and `cross_city_move` is true, so this section is included.  

**Evidence Rules Out:**  
- **Section for `company_equipment`:** The `company_equipment` flag is true, but no section in the final draft includes fields related to equipment (e.g., `equipment_type`, `issue_date`). The reference data includes such fields, but they are not part of the required sections in this case. This suggests that `company_equipment` does not independently require a section, though it may be part of another section (e.g., `d` or `f`) not included in the final draft.  

**Unresolved Alternatives:**  
- **Section `d` (Handover Method):** The `handover_method` and `handover_date` fields are present in the reference data, but the final draft does not include this section. This could indicate that `handover_method` is not required in this scenario, or that it is part of another section (e.g., `e` or `c`).  
- **Section `f` (Access Slot/Relocation Support):** The `access_slot` and `relocation_contact` fields are included in the final draft, but the `relocation_support` flag is not explicitly tied to a section. This may require further analysis of the catalog to determine if `relocation_support` is a separate section.  

**Applicability:**  
The final draft includes sections `a`, `b`, `c`, and `e`, which align with the attributes `cohort_training`, `cross_city_move`, and the explicit fields in the work order. The absence of sections for `company_equipment` or `handover_method` suggests these are not required in this instance, though they may depend on additional context or catalog rules not explicitly tested here.
