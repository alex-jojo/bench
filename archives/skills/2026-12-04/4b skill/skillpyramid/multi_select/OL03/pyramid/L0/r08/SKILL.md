---
name: multi-select-ol03-r08
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Rules**
---

**Provisional Skill: Onboarding Letter Section Inclusion Rules**  
The observations establish that when **cross_city_move** is true, the **handover_method** and **handover_date** (section `d`) are included in the letter. When **cohort_training** is true, the **training_session** and **training_date** (section `c`) are required. The **contact_name** and **contact_email** (section `b`) are always included, as are **position** and **start_date** (section `a`).  

**Rules Supported by Evidence**:  
- **Section `a` (Position/Start Date)**: Always required.  
- **Section `b` (Contact Info)**: Always required.  
- **Section `c` (Training)**: Required if `cohort_training` is true.  
- **Section `d` (Handover)**: Required if `cross_city_move` is true.  

**Evidence Rules Out**:  
- **Company equipment** (true in this case) and **relocation-related sections** (e.g., `relocation_contact`, `relocation_deadline`) are not included, even though their attributes are true. This suggests they are not required in this scenario, likely due to `support_requested` being false.  

**Unresolved Alternatives**:  
- **Company equipment** (true) might be required in other cases where `support_requested` is true or other attributes apply.  
- **Relocation sections** could be required if `support_requested` is true, but this case does not confirm that.  

**Applicability**:  
- The policy dictates that sections are included based on attribute combinations, but the current evidence does not resolve all possibilities. For example, the absence of company equipment section in this case does not prove it is never required.  

**Trajectory ID**: R08 (steps 1–4, final draft).
