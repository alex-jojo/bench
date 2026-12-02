---
name: multi-select-ol11-r08
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that when `cross_city_move` is true and `support_requested` is true, the required sections for the onboarding letter are **a**, **b**, and **f**. These sections are included in the final draft with correct field values, leading to `task_success`: true.  

**Supported Rules:**  
1. **Section a (Position & Start Date):** Required for all employees, as it is always included in the catalog.  
2. **Section b (Contact Info):** Required when `support_requested` is true, as the employee’s contact details are necessary for coordination.  
3. **Section f (Access Slot):** Required when `normally_remote` is true, as the access slot aligns with remote work logistics.  

**Excluded Possibility:**  
The trajectory does not include **section d** (relocation contact/relocation deadline), which is present in the reference. However, the task success implies that **section d is not required** in this case. This may stem from the employee’s `cross_city_move` being resolved via `handover_method` (desk pickup) rather than direct relocation support, though this is untested.  

**Unresolved Alternative:**  
Whether **section e** (training details) is required when `cohort_training` is false. The trajectory omits section e, but the policy allows for sections to be optional. The absence of section e in the final draft does not definitively rule it out, as the task success depends only on required sections.  

**Key Evidence:**  
- **Trajectory ID R08:** Sections a, b, f are included with correct fields, leading to `task_success`: true.  
- **Reference Data:** Sections d and e exist but are not included in the final draft, suggesting they are not required for this specific work order.
