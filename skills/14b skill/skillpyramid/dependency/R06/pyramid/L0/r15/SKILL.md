---
name: dependency-r06-r15
description: |
  Provisional Skill: Prerequisite Validation for Mapping Operations
---

### Provisional Skill: Prerequisite Validation for Mapping Operations

**Observations from Trajectory R15:**
- The `map_lines` operation failed (voided the candidate) when executed after `index_accounts` but before `expand_store` or `aggregate`.
- The `account_index` was successfully created, but the `store_expanded` and `mapped_rows` were missing from available outputs at the time of the failed `map_lines` call.
- The required deliverable (`store_totals`) was never produced, indicating the `aggregate` tool was not applied.

**Supported Rules:**
1. **Prerequisite Dependency:**  
   `map_lines` requires prior completion of `expand_store` (to expose store groups) and availability of `mapped_rows` (which depends on `source_rows`). The failure in R15 suggests `map_lines` was applied without these prerequisites, invalidating the operation.

2. **Order of Operations:**  
   The correct sequence likely involves:  
   `index_accounts` → `expand_store` → `map_lines` → `aggregate` (to produce `store_totals`).  
   Skipping `expand_store` (as in R15) blocks access to necessary data for mapping.

**Unresolved Cases:**
- **Untested Possibility:** Could `map_lines` succeed if `expand_store` was performed first? (Not confirmed in this trajectory.)
- **Evidence-Ruled-Out:** Applying `map_lines` without `expand_store` or `source_rows` is invalid (per R15’s failure).

**Alternative Explanations:**  
The failure might also stem from missing `source_rows` (not explicitly addressed in the trajectory). However, the observed dependency on `expand_store` is strongly implied by the voided `map_lines` attempt.  

**Applicability:**  
This skill applies to tasks requiring `mapped_rows` and `store_totals`, where expansion operations are explicitly required before mapping or aggregation.
