---
name: multi-select-ol11-r09
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**  
The observations establish that the onboarding letter includes sections **a, b, d, e** for the given work order. These sections are determined by the following rules:  

1. **Section a (Position & Start Date)**: Always required, as the position and start date are fixed in the reference and not contingent on attributes.  
2. **Section b (Contact Info)**: Included due to the presence of a contact name and email in the reference, though no explicit attribute directly triggers it.  
3. **Section d (Handover Details)**: Required because `cross_city_move` is true, necessitating a handover method (desk pickup) and date.  
4. **Section e (Relocation Details)**: Required due to `cross_city_move` and `support_requested` being true, which mandate relocation contact and deadline.  

**Rules Excluded**:  
- **Section c (Training)** is excluded because `cohort_training` is false, aligning with the policy that training sections are not required when cohort training is not mandated.  
- **Sections f (Access Slot, Referral Code, Benefit Name)** are not included, as their inclusion is not triggered by the attributes (e.g., `normally_remote` is false, but access slot is not explicitly tied to relocation).  

**Unresolved Alternatives**:  
- **Section c (Training)**: While `cohort_training` is false, the reference includes `training_session` and `training_date`. However, the final draft omits this section, suggesting it is not required under the current policy. This remains untested for cases where `cohort_training` is false but training is still needed.  
- **Section f (Access Slot, Referral Code, Benefit Name)**: These fields are present in the reference but not included in the draft. Their inclusion depends on unverified attributes (e.g., `normally_remote` or `benefit_name`), which are not explicitly tied to the work order’s conditions.  

**Key Evidence**:  
- The successful draft includes **a, b, d, e** when `cross_city_move` and `support_requested` are true.  
- The absence of **c** and **f** is confirmed by the final draft and the policy’s focus on attributes like `cohort_training` and `cross_city_move`.  

**Applicability**:  
- **Always Required**: Sections **a** and **b** (position, contact info).  
- **Conditional Required**: Sections **d** and **e** (handover, relocation) when `cross_city_move` and `support_requested` are true.  
- **Excluded**: Section **c** (training) when `cohort_training` is false.  

**Unverified Cases**:  
- Whether `normally_remote` or other attributes influence sections **f**.  
- Whether `cohort_training` being false still necessitates training-related sections (section **c**).  

This skill reflects the observed patterns in the trajectory, preserving alternative explanations for unresolved cases.
