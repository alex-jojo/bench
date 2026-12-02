---
name: multi-select-ol04-r08
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Attributes**  

**Supported Rules:**  
1. **Section `a` (Position & Start Date):** Always required. The employee’s role (`position`) and start date are fixed attributes, regardless of other flags.  
2. **Section `b` (Contact Info):** Always required. Contact details (`contact_name`, `contact_email`) are mandatory for all employees.  
3. **Section `c` (Training):** Required when `cohort_training` is true. The employee’s cohort training session (`training_session`, `training_date`) is explicitly provided in the work order.  
4. **Section `e` (Relocation):** Required when `support_requested` is true. The relocation contact and deadline (`relocation_contact`, `relocation_deadline`) are included to fulfill the employee’s request.  

**Evidence Rules Out:**  
- **Section `d` (Handover Method/Date):** Not included because `cross_city_move` is false. The handover method (`handover_method`, `handover_date`) is irrelevant for on-site hires.  
- **Section `f` (Benefit Name):** Not included because the benefit name (`benefit_name`) is not explicitly tied to any attribute (e.g., `support_requested` or `normally_remote`).  

**Unresolved Alternatives:**  
- **Section `d` (Handover Method/Date):** If `cross_city_move` were true, this section might be required. However, the current evidence does not confirm this.  
- **Section `f` (Benefit Name):** The benefit name (`benefit_name`) could be required if `support_requested` is true, but the reference data does not explicitly link this attribute to the section.  

**Applicability:**  
- The draft includes only sections `a`, `b`, `c`, and `e`, which align with the attributes (`cohort_training`, `support_requested`) and fixed requirements. Sections `d` and `f` are excluded based on attribute values and reference data.  

**Trajectory Cite:**  
- **Trajectory ID:** R08  
- **Observation:** The final draft includes sections `a`, `b`, `c`, and `e` with correct fields, leading to `task_success`: true.
