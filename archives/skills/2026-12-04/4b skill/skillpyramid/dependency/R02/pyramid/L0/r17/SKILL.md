---
name: dependency-r02-r17
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
After indexing accounts (`index_accounts`), the required output `mapped_rows` must be generated via `map_lines` rather than `aggregate`. The trajectory confirms that `aggregate` fails when applied after `index_accounts`, ruling out its use in this context. The untested possibility is whether `map_lines` (which directly produces `mapped_rows`) is the correct tool, as the trajectory did not attempt it.  

**Observations:**  
- `index_accounts` succeeded, adding `account_index` to available outputs.  
- `aggregate` failed with `candidate_void`, ending the task.  
- `map_lines` was not used, leaving its applicability unresolved.  

**Rules Established:**  
- `aggregate` cannot be used to produce `mapped_rows` when `index_accounts` is already applied.  
- `map_lines` is the only tool that directly generates `mapped_rows`, but its efficacy in this case was not tested.  

**Unresolved Case:**  
The failure of `aggregate` may stem from incorrect grouping keys or missing prerequisites, but `map_lines` remains a valid, untested alternative for producing the required output.
