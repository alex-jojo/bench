---
name: multi-select-ol11-r08
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules  
**Supported Rule:**  
When `normally_remote` is **true** and `support_requested` is **false**, the required sections are **a**, **b**, and **f**.  
- **Section a** (Position, Start Date): Always required for all employees.  
- **Section b** (Contact Name, Email): Required if the employee is remote or has a designated contact.  
- **Section f** (Access Slot): Required if the start date is specified and the employee is remote.  

**Evidence:**  
- Trajectory **R08** (successful task_success) includes sections **a**, **b**, and **f** with correct fields.  
- Flags `normally_remote: true` and `support_requested: false` align with the inclusion of these sections.  
- Sections **d** (relocation support) and **e** (equipment) were omitted, consistent with `cross_city_move: false` and `company_equipment: false`.  

**Unresolved Alternatives:**  
- **Section d** (relocation support): Could be required if `support_requested` were **true**, but this case rules it out.  
- **Section e** (equipment): Might be required if `company_equipment` were **true**, but this case rules it out.  
- **Section c** (training): Not included here, but could be required if `cohort_training` were **true**.  

**Limitation:**  
This rule applies only to the observed conditions. Other attribute combinations may require different sections.
