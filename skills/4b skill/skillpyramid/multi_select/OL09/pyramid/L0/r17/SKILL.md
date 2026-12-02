---
name: multi-select-ol09-r17
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**  

**Established Rules:**  
1. **Cross-City Move (true)** requires inclusion of **section e (relocation details)**, as evidenced by the final draft containing `relocation_contact` and `relocation_deadline`.  
2. **Support Requested (true)** necessitates **section e** (relocation) and **section d (handover method)**, both present in the draft.  
3. **Company Equipment (true)** is not explicitly tied to a required section in the final draft, suggesting ambiguity in policy application.  
4. **Position and Contact Info (sections a and b)** are always included, as their fields match the reference data and are present in the draft.  

**Excluded Possibilities:**  
- **Section c (training)** is omitted despite `training_session` and `training_date` in the reference, likely because `cohort_training` is false (policy rule: training sections are conditional on cohort training).  
- **Section f (access slot)** and **section g (benefits)** are not included, despite their presence in the reference. This may reflect unresolved policy ambiguity about their applicability to the employee’s attributes.  

**Unresolved Alternatives:**  
- **Company Equipment (true)**: No section in the final draft explicitly addresses equipment (e.g., a section for equipment issuance). The reference includes `benefit_name`, but it is not included in the draft, leaving open whether this attribute triggers a required section.  
- **Normally Remote (false)**: The absence of section f (access slot) or section g (benefits) may depend on untested policy rules about remote work or benefits, which are not confirmed by the trajectory.  

**Citations:**  
- Trajectory `R17` confirms inclusion of sections a, b, d, e under cross-city move and support requested.  
- The omission of sections c, f, g aligns with policy rules for cohort training and untested rules for equipment/benefits.  

**Conclusion:** The draft adheres to rules for cross-city moves and support requests but leaves unresolved whether other attributes (equipment, benefits) require additional sections.
