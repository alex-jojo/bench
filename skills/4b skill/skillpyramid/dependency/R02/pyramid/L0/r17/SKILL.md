---
name: dependency-r02-r17
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that applying the `aggregate` tool in this context voids the candidate, ruling out its use when the required output is `mapped_rows`. The evidence confirms that `aggregate` fails here, but `map_lines` (an untested possibility) could alternatively achieve the target if applied instead.  

**Rules Established:**  
- **Tested Rule:** `aggregate` cannot be used to produce `store_totals` when the deliverable requires `mapped_rows` (as it causes irreversible failure).  
- **Untested Possibility:** `map_lines` (which produces `mapped_rows`) may be valid but was not attempted in this trajectory.  

**Alternative Explanations:**  
- The failure of `aggregate` might stem from missing prerequisites (e.g., `account_index` not being properly linked to `source_rows`).  
- The required output `mapped_rows` could still be achieved via `map_lines`, but this path was not explored in the recorded steps.  

**Citations:**  
- Trajectory ID: `R17`, Step 4 (`aggregate` failed with `candidate_void`).  
- Terminal outcome: `task_success`: false, `correct_submission`: false.
