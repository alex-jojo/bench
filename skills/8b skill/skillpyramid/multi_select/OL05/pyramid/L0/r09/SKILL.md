---
name: multi-select-ol05-r09
description: |
  Provisional Skill: Onboarding Letter Section Inclusion for Cross-City Moves
---

### Provisional Skill: Onboarding Letter Section Inclusion for Cross-City Moves

**Supported Rules:**  
When `cross_city_move` is **true**, the following sections are required:  
- **Section a** (Position, Start Date): Always required, as these are standard onboarding details.  
- **Section b** (Contact Name, Email): Always required, to ensure direct communication.  
- **Section f** (Access Slot): Required when `cross_city_move` is true, aligning with relocation timelines.  

**Evidence:**  
- The successful trajectory (ID: R09) included sections **a**, **b**, and **f** when `cross_city_move` was true.  
- The `training_session` and `training_date` (from reference data) were not included, indicating that **section e** (training details) is not required in this case, despite `cohort_training` being true. This suggests the policy for section e may depend on other attributes (e.g., `support_requested`), which was false here.  

**Unresolved Alternatives:**  
- **Section e** (Training): Could be required if `cohort_training` is true, but the evidence does not confirm this. The task success does not rule out alternative policies (e.g., section e is only required if `support_requested` is true).  
- **Section d** (Relocation Support): Not included, but `support_requested` was false. However, the policy might require it when `cross_city_move` is true regardless of `support_requested`.  

**Caveats:**  
- A single example (R09) does not establish universal rules. For instance, `section e` might be required in other cases where `cohort_training` is true.  
- The policy for `section f` (access slot) may depend on `cross_city_move` and `start_date`, but further testing is needed.  

**Citation:**  
- Trajectory R09: `cross_city_move` = true, `cohort_training` = true, `support_requested` = false. Sections a, b, f were included; section e was omitted.
