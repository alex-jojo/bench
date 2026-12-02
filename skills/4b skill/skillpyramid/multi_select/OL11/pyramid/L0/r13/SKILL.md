---
name: multi-select-ol11-r13
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**  

**Supported Rules:**  
- **Sections a, b, c, e, f are required** when:  
  - `cohort_training` is true (training details in section c).  
  - `cross_city_move` and `support_requested` are true (relocation info in section e).  
  - `normally_remote` is true (access slot in section f).  
  - `company_equipment` is false (no equipment section needed).  

**Evidence-Ruled-Out Possibilities:**  
- **Sections d and g are not included** in the final draft, suggesting they are **not required** for this employee’s attributes.  
  - Section d (e.g., "benefits") is omitted despite reference data, possibly because the employee’s `normally_remote` status or `company_equipment` false value excludes it.  
  - Section g (e.g., "handover") is omitted despite reference data, possibly due to the `handover_method` being "courier delivery" (not "email" or "online").  

**Unresolved Alternatives:**  
- **Section d ("benefits")** might be required if the employee’s `normally_remote` status or `cross_city_move` triggers a benefit-related section.  
- **Section g ("handover")** could be required if the `handover_method` were "email" instead of "courier delivery," but the current data rules it out.  

**Key Observations:**  
- The final draft includes only sections directly tied to `cohort_training`, `cross_city_move`, and `normally_remote` attributes.  
- The omission of sections d and g aligns with the policy’s "always required," "never required," or "required according to at most two attributes" criteria.  
- The task success confirms that the included sections are correct, but the absence of others does not definitively rule them out in all cases.  

**Trajectory ID:** R13  
**Final Draft Sections:** a, b, c, e, f (all fields correct).
