---
name: multi-select-ol05-r08
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules:**
- **Include section `a` (position/start date)** if the work order contains `position` and `start_date` fields in the reference data.  
  *Evidence:* Observed in trajectory **R08** (task_success: true) with `position` and `start_date` present.  
- **Include section `b` (contact info)** if `contact_name` and `contact_email` are provided in the reference.  
  *Evidence:* Trajectory **R08** included these fields.  
- **Include section `c` (training details)** if `training_session` and `training_date` are in the reference.  
  *Evidence:* Trajectory **R08** used these fields.  
- **Include section `d` (handover info)** if `handover_method` and `handover_date` are present.  
  *Evidence:* Trajectory **R08** included these.  
- **Include section `f` (access slot)** if `access_slot` is explicitly provided.  
  *Evidence:* Trajectory **R08** used this field.  

**Excluded Cases:**  
- **No section for `company_equipment`** (flag: true) or `relocation support` (flag: false).  
  *Observation:* Despite `company_equipment` being true, no section was included. This suggests the flag may not directly map to a required section, or the reference lacks fields for such a section.  

**Unresolved Alternatives:**  
- **Conditional inclusion based on flags:** The policy requires evaluating sections against attributes (e.g., `normally_remote`, `cross_city_move`). However, trajectory **R08** did not test whether these flags affect section inclusion (e.g., no section for remote work setup despite `normally_remote`: true).  
- **Missing sections:** It is unclear whether sections for `relocation support` (flag: false) or `company_equipment` (flag: true) exist in the catalog or require additional conditions.  

**Conclusion:**  
Sections are included based on the presence of their required fields in the reference data, not directly on the flags. Flags like `company_equipment` or `normally_remote` may influence other sections not tested here. Avoid assuming flag-driven inclusion without explicit reference data.
