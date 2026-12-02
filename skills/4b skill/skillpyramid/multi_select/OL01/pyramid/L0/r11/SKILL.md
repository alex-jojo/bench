---
name: multi-select-ol01-r11
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**  

**Supported Rules:**  
1. **Section `a` (Position & Start Date):** Always required. The `position` field is fixed as "Design Assistant," and `start_date` is derived from the work order.  
2. **Section `b` (Contact Info):** Always required. `contact_name` and `contact_email` are mandatory for all employees.  
3. **Section `c` (Training):** Required when `cohort_training` is true. The `training_session` and `training_date` fields are included because the employee attends cohort training.  
4. **Section `d` (Handover):** Required when `cross_city_move` is false. The `handover_method` and `handover_date` are included despite the employee not moving, as equipment is issued (`company_equipment` is true).  
5. **Section `f` (Access Slot):** Required when `normally_remote` is true. The `access_slot` is included because the employee typically works remotely.  

**Evidence-Ruled-Out Possibility:**  
- **Section `e` (Relocation):** Not included in the draft. The `support_requested` flag is false, and the `relocation_deadline` is absent, indicating relocation support is not required.  

**Unresolved Alternative:**  
- **Section `g` (Benefits):** The `benefit_name` (e.g., "museum pass") is present in the reference but not included in the draft. This may depend on untested attributes (e.g., `support_requested` or `company_equipment`), though the trajectory does not clarify its inclusion criteria.  

**Applicability Notes:**  
- Sections are determined by explicit attribute matches (e.g., `cohort_training` → section `c`).  
- Section `d` includes handover details even without a cross-city move, suggesting handover is always required when equipment is issued.  
- Section `f` is tied to remote work, but no other attribute (e.g., `normally_remote`) is explicitly linked to other sections in the trajectory.  

**Trajectory ID:** R11  
**Observations:** All required sections (a, b, c, d, f) are correctly included, with no duplicates or errors. The final draft aligns with the reference data and attributes.
