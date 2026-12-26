---
name: dependency-r10-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The `index_accounts` tool requires the `store_expanded` output to be available before application. Applying `index_accounts` without prior `store_expanded` (as in this trajectory) voids the candidate, confirming that store expansion is a prerequisite for this step.  

**Observed Conditions:**  
- `expand_period` and `expand_account` were successfully applied, producing `period_expanded` and `account_expanded`.  
- `index_accounts` failed with a candidate void, ending the order.  
- `store_expanded` was present in available outputs but not explicitly expanded in the trajectory.  

**Tested vs. Untested Possibilities:**  
- **Tested (evidence rules out):** `index_accounts` cannot be applied without `store_expanded`. The failure in this trajectory confirms this dependency.  
- **Untested (alternative explanation):** Could `index_accounts` succeed if `store_expanded` was not explicitly expanded? The trajectory did not test this, as `store_expanded` was already in available outputs (from the base worksheet).  

**Resolution:**  
The skill emphasizes that `store_expanded` must be explicitly expanded (via `expand_store`) before `index_accounts` to avoid candidate voiding. This aligns with the tool’s dependency on grouping keys (e.g., store, account, period) for accurate indexing.
