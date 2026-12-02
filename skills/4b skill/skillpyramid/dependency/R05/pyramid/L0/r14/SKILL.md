---
name: dependency-r05-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The application of `index_accounts` after `expand_account` voids the candidate, even if `account_index` is already present in `available_outputs`. This is evidenced by the trajectory where `index_accounts` was applied, leading to a candidate void and task failure.  

**Observed Conditions:**  
- `expand_account` was successfully applied (produced `account_expanded`).  
- `account_index` was already in `starting_stock` and remained in `available_outputs` after `expand_account`.  
- Applying `index_accounts` without explicit prerequisites (e.g., `account_expanded` already being active) voids the candidate, as seen in the terminal outcome.  

**Tested vs. Ruled-Out Possibilities:**  
- **Tested:** `index_accounts` applied after `expand_account` → **Voided candidate** (terminal result).  
- **Ruled-Out:** Applying `index_accounts` without `account_expanded` or `account_index` (prerequisites not met) would also void the candidate, but this scenario was not explicitly tested in the trajectory.  

**Unresolved Cases:**  
- Whether `index_accounts` can be applied without `expand_account` (e.g., if `account_index` is already valid).  
- Whether `source_rows` can be directly published without intermediate steps like `map_lines` or `aggregate` (required output not achieved in this trajectory).  

**Alternative Explanations:**  
- The voided candidate might have been due to a conflict between `index_accounts` and existing `account_index`, not a prerequisite failure.  
- The task could have succeeded if `index_accounts` was skipped, allowing `expand_account` and `expand_store` to proceed without conflicting operations.  

**Applicability Rules:**  
- `index_accounts` must not be applied if `account_index` is already present or if `expand_account` has not been performed.  
- `publish` is only valid when all required outputs (`source_rows`, `store_totals`, etc.) are explicitly generated and validated.
