---
name: dependency-r07-r19
description: |
  Provisional Skill: Account Index Creation Dependency
---

### Provisional Skill: Account Index Creation Dependency

**Supported Rule:**  
To deliver the `account_index` output, the sequence must include:  
1. Expanding required groups (`expand_store`, `expand_account`, `expand_period`) to unlock source data.  
2. Building the batch index via `index_accounts` before publication.  
3. Validating available outputs via `inspect` to confirm prerequisites are met.  

**Applicability:**  
This rule applies when the target deliverable is `account_index` and the starting_stock includes `base_worksheet`, `account_expanded`, and `period_expanded`. It assumes the supplier’s batch is already present and unaltered.  

**Unresolved Cases:**  
- **Alternative Path:** If `account_expanded` is already available (as in this case), `expand_account` might be redundant. However, the trajectory’s failure suggests it is required to unlock `source_rows` for indexing.  
- **Order of Operations:** The trajectory’s premature `publish` (before `index_accounts`) caused rejection. This rules out `publish` as a valid step unless `account_index` is already present.  

**Evidence:**  
- Trajectory R19’s `publish` failed due to missing `account_index`, confirming that `index_accounts` is mandatory.  
- The `expand_store` step added `store_expanded`, but without `index_accounts`, the index could not be built.  

**Caveats:**  
- This rule does not generalize to deliverables requiring `mapped_rows` or `store_totals`, which depend on different tools (`map_lines`, `aggregate`).  
- A single failure (e.g., R19) cannot confirm an "always" rule; other trajectories might succeed with omitted steps.
