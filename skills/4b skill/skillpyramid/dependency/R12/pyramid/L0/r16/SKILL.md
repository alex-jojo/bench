---
name: dependency-r12-r16
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the `map_lines` operation failed due to an untested prerequisite: the account dictionary was not attached (`dictionary_attached` not present in available outputs). This failure rules out the possibility of missing `source_rows` (they were available) but leaves open the need for `load_dictionary` to be called before mapping.  

**Supported Rules:**  
1. **Prerequisite Check:** `map_lines` requires `dictionary_attached` (untested in this case).  
2. **Single-Use Processing:** Applying `map_lines` after `index_accounts` but before `load_dictionary` voids the candidate, as the dictionary is unattached.  
3. **Failure Diagnosis:** The failure at step 4 (terminal `task_success`: false) is tied to the unmet prerequisite of `dictionary_attached`, which is not confirmed by the trajectory.  

**Unresolved Cases:**  
- The failure could also stem from conflicts between `account_index` and `source_rows` (untested).  
- The `load_dictionary` tool was not called, but its absence is not definitively linked to the failure (alternative explanation: mapping logic requires it).  

**Citations:**  
- Trajectory `R16` step 4: `map_lines` failed with `candidate_void` after `index_accounts` but before `dictionary_attached`.  
- Terminal state: `correct_submission`: false, `scrapped`: true.
