---
name: multi-select-ol11-r06
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
Include **sections a, b, c, d, and f** when the following conditions are met:  
- **Section a** (position and start date): Always required.  
- **Section b** (contact details): Always required.  
- **Section c** (training session and date): Required if `cohort_training` is **true** (observed in this case).  
- **Section d** (handover method and date): Required if `company_equipment` is **true** (observed in this case).  
- **Section f** (access slot): Required if `normally_remote` is **true** (observed in this case).  

**Evidence:**  
- In this episode (`T25`), `cohort_training`, `company_equipment`, and `normally_remote` were all **true**, and the corresponding sections **c, d, and f** were included in the successful draft.  
- Sections **a** and **b** were included regardless of flags, suggesting they are always required.  

**Unresolved Alternatives:**  
- **Untested possibilities:**  
  - Could `section d` (handover) also be required if `cross_city_move` is **true**? (Not ruled out here.)  
  - Could `section f` (access slot) be required even if `normally_remote` is **false**? (Not tested.)  
- **Ruled out:**  
  - `cross_city_move` and `support_requested` were **false** in this case, and sections related to relocation or support (e.g., "relocation contact," "relocation deadline") were **not** included, suggesting they are conditionally excluded when these flags are false.  

**Note:** A single example cannot establish universal rules. For instance, `section c` might be required under other conditions (e.g., if `training_date` is provided regardless of `cohort_training`). Further data is needed to confirm exclusivity.
