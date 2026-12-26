---
name: multi-select-ol09-r15
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Rules**
---

**Provisional Skill: Onboarding Letter Section Inclusion Rules**  
The observations establish that the onboarding letter includes specific sections based on the employee’s attributes. The following rules are supported:  
- **Section `a` (Position & Start Date)**: Always required, regardless of attributes.  
- **Section `b` (Contact Details)**: Required when `support_requested` is true.  
- **Section `c` (Training Session)**: Required when `cohort_training` is true.  
- **Section `d` (Handover Details)**: Required when `support_requested` is true, regardless of `cross_city_move`.  
- **Section `f` (Access Slot)**: Required when `normally_remote` is true.  

**Unresolved Alternatives**:  
- **Section `d`**: The evidence does not rule out the possibility that `cross_city_move` might also influence its inclusion, though the current case (with `cross_city_move` false) still includes it due to `support_requested` being true.  
- **Section `e` (Company Equipment)**: The reference data includes this section, but the final draft omits it. This could be due to `company_equipment` being true (as per the work order), but the policy allows sections to be excluded if not required by attributes. However, the evidence does not confirm whether `company_equipment` directly dictates inclusion of `e`.  

**Applicability**:  
- The final draft includes sections `a`, `b`, `c`, `d`, and `f` based on the attributes: `support_requested`, `cohort_training`, `normally_remote`, and the universal requirement for `a`.  
- Sections not included (e.g., `e`, `g`) are not ruled out but may be excluded due to policy constraints or untested conditions.  

**Policy Implications**:  
- The fixed policy prioritizes attribute-based inclusion, but the reference sheet’s values do not always align with the final draft, suggesting that some sections may be conditionally required based on untested combinations of attributes.
