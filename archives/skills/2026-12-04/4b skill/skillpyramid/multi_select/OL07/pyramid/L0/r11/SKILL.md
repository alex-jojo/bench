---
name: multi-select-ol07-r11
description: |
  **Provisional Skill: Onboarding Letter Sections Based on Employee Attributes**
---

**Provisional Skill: Onboarding Letter Sections Based on Employee Attributes**  
The observations establish that the onboarding letter includes sections **a, b, c, e, f** for the given employee, with the following rules:  
- **Section a (Position/Start Date)** is always required, as it contains universal employee details (position and start date).  
- **Section b (Contact Info)** is always required, as it includes essential contact details (name and email).  
- **Section c (Training)** is required when **cohort_training** is true (employee attends training).  
- **Section e (Relocation)** is required when **cross_city_move** is true (employee moves between cities) and **support_requested** is true (relocation support is needed).  
- **Section f (Access Slot)** is required when **normally_remote** is true (employee works remotely).  

**Un-tested Possibility**:  
Section **d (Handover Method/Date)** may be required for **cross_city_move** (true), but the final draft excludes it. The evidence does not confirm whether this section is conditionally required in this instance.  

**Evidence Rules Out**:  
Section **d** is not included in the final draft, and the task succeeds with the other sections. This suggests that, for this specific case, **section d is not required** despite **cross_city_move** being true, possibly due to alternative policies or attributes not triggering it.  

**Alternative Explanation**:  
The absence of section d could be due to the **handover_date** being included in section e (relocation_deadline) or a policy that prioritizes relocation details over handover logistics. The trajectory does not provide enough data to resolve this ambiguity.  

**Applicability**:  
- **Always Required**: Sections a, b.  
- **Conditionally Required**: Sections c (cohort_training), e (cross_city_move + support_requested), f (normally_remote).  
- **Unresolved**: Section d (cross_city_move).
