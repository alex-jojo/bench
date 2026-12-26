---
name: multi-select-ol04-r13
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The **relocation section (e)** is required when `cross_city_move` is true. The **training section (c)** is not required when `cohort_training` is false, as evidenced by the inclusion of section `c` in the draft despite `cohort_training` being false, which led to a task failure. The **equipment section** is not included in the draft despite `company_equipment` being true, suggesting unresolved ambiguity about its conditional requirement.  

**Supported Rules:**  
- **Relocation section (e)** is required when `cross_city_move` is true (confirmed by the inclusion of section `e` in the final draft).  
- **Training section (c)** is not required when `cohort_training` is false (evidence: the draft includes section `c` despite `cohort_training` being false, which contradicts the policy’s implicit assumption that training is tied to cohort training).  

**Rules Out:**  
- The **equipment section** is not included in the draft despite `company_equipment` being true, indicating that the policy’s conditional inclusion of equipment sections is not definitively established.  

**Unresolved Alternatives:**  
- The **equipment section** may be required regardless of `company_equipment` (e.g., if the policy mandates all employees to receive equipment, even if not explicitly stated).  
- The **training section** might be required for other reasons (e.g., cross-city moves or relocation support), even if `cohort_training` is false.  

**Evidence Cited:**  
- Trajectory ID `R13`: Section `c` (training) included despite `cohort_training` being false.  
- Trajectory ID `R13`: Section `e` (relocation) included despite `support_requested` being false.  
- Trajectory ID `R13`: Task success is false due to missing equipment section (if required).
