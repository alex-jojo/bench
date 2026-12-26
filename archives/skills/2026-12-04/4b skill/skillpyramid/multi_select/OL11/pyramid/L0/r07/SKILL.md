---
name: multi-select-ol11-r07
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Rules**
---

**Provisional Skill: Onboarding Letter Section Inclusion Rules**  
The observations establish that sections **a**, **b**, and **d** are required in the letter based on the work order flags:  
- **Section a** (position, start date) is always required, as the reference values match the work order's "position" and "start_date".  
- **Section b** (contact name, email) is required due to the "support_requested" flag being true.  
- **Section d** (handover method, date) is required because the "cross_city_move" flag is false, and the "handover_date" is specified in the reference.  

**Rules Excluded**:  
- **Section a duplication** is invalid, as the policy prohibits duplicate sections. The second write to section a (step 4) failed to meet the "exactly one copy" criterion, despite correct field values.  

**Untested Possibility**:  
- Whether **section c** (training-related fields) is required when "cohort_training" is false. The reference sheet includes section c's fields, but the work order's "cohort_training" is false. The evidence does not confirm or deny this, leaving it unresolved.  

**Alternative Explanation**:  
The duplicate section a might reflect a misunderstanding of the policy, but the reference sheet explicitly defines all sections, including those not applied (e.g., section c). The task success failure stems from the duplicate, not missing sections.  

**Cited Trajectory**:  
- Step 1: Correctly writes section a.  
- Step 2: Correctly writes section b.  
- Step 3: Correctly writes section d.  
- Step 4: Duplicate section a (invalid).  
- Step 5: Submit (fails due to duplicate).
