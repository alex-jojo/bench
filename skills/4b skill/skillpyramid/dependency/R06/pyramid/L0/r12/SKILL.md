---
name: dependency-r06-r12
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Applying `index_accounts` without prior `map_lines` results in a candidate void.**  

**Observations establish:**  
- The `index_accounts` tool failed with `candidate_void` in trajectory `R12`, ending the work order.  
- The required output `account_index` was not produced, and `mapped_rows` (a potential prerequisite for `index_accounts`) was not generated.  
- The supplier’s batch included `base_worksheet` and `account_expanded`, but `account_index` was missing, indicating the operation was not pre-performed.  

**Untested possibility vs. ruled-out case:**  
- **Ruled out:** The failure was not due to the supplier pre-performing `index_accounts` (since `account_index` was missing).  
- **Untested:** The failure may stem from missing `mapped_rows` (required for `index_accounts`), as the tool’s description does not explicitly define dependencies.  

**Alternative explanations preserved:**  
- The failure could also result from an irreconcilable conflict in grouping keys (e.g., unexpanded `period` or `store` groups).  
- The tool’s single-use constraint might have invalidated the operation even if prerequisites were met.  

**Applicability:**  
- **Rule:** `index_accounts` requires `mapped_rows` to be present.  
- **Exception:** If `mapped_rows` is missing, `index_accounts` cannot proceed.  
- **Unresolved:** Whether `mapped_rows` is a hidden prerequisite or a misordered step.
