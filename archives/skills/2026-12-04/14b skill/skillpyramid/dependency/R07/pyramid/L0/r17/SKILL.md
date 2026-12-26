---
name: dependency-r07-r17
description: |
  Provisional Skill: **Index Accounts Before Mapping Lines**
---

### Provisional Skill: **Index Accounts Before Mapping Lines**

**Supported Rule:**  
To generate `mapped_rows` (the required deliverable), `index_accounts` must be executed first to establish the account index. This enables `map_lines` to assign reporting lines to source accounts. The trajectory confirms this:  
- **Observation:** `index_accounts` was successfully applied (step 2), producing `account_index`, which is a prerequisite for `map_lines`.  
- **Failure Cause:** The attempt to use `aggregate` (step 4) failed because `mapped_rows` (the input for aggregation) had not yet been generated. This rules out `aggregate` as a valid step for this task.  

**Untested Possibility:**  
Whether `map_lines` can be executed without `index_accounts` is unresolved. The evidence does not confirm this, but the task’s failure suggests it is not required.  

**Alternative Explanations:**  
- The `dictionary_attached` (from starting_stock) might implicitly provide mapping data, but this is not confirmed.  
- The `account_expanded` (from starting_stock) could contain sufficient metadata for `map_lines`, but the trajectory does not test this.  

**Applicability:**  
This rule applies when the deliverable is `mapped_rows` and `index_accounts` is in the tool list. It does not address tasks requiring `store_totals` or `account_index` as final outputs.  

**Cited Trajectory:**  
- **R17:** `index_accounts` (step 2) succeeded, but `aggregate` (step 4) failed due to missing `mapped_rows`.
