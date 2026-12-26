---
name: multi-select-ol07-r07
description: |
  **Skill:**
---

**Skill:**  
**Rule:** If `cross_city_move` is true and `support_requested` is true, then sections **a**, **b**, **c**, **e**, and **d** are required.  
**Applicability:** This rule applies to the instance where `cross_city_move: true`, `support_requested: true`, and `normally_remote: false`.  
**Evidence:**  
- Sections **a**, **b**, **c**, and **e** were correctly written once (rewarded) and duplicated (unrewarded).  
- Section **d** (containing `handover_method`, `handover_date`, `access_slot`, `referral_code`, `benefit_name`) was omitted, which may be required for cross-city moves.  
- The duplicate section **a** (second write) earned 0 reward, confirming that duplicates invalidate the draft.  
- Task failure (`task_success: false`) confirms missing sections or duplicates.  

**Unresolved Alternatives:**  
- Whether **section d** is required based on `cross_city_move` and `support_requested` remains untested. The evidence does not explicitly link **section d** to these flags, but its absence in the final draft suggests it may be necessary.  
- The duplicate **section a** confirms that sections must be unique, but the policy allows for multiple writes as long as the first correct copy is valid.  

**Trajectory ID:** R07  
**Observations:**  
- The second write of **section a** was invalid (reward 0), but the first write was correct.  
- **Section d** was not written, potentially causing the task failure.
