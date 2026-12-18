---
name: dependency-r06-r05
description: |
  Provisional Skill: **Mapping Lines Requires Expanded Store and Indexed Accounts**
---

### Provisional Skill: **Mapping Lines Requires Expanded Store and Indexed Accounts**

**Supported Rules:**  
1. **Dependency Chain:** To produce `mapped_rows`, the worksheet must first have `account_index` (from `index_accounts`) and `store_expanded` (from `expand_store`).  
   - Observed in trajectory R05: `index_accounts` (Step 1) and `expand_store` (Step 2) were executed before `map_lines` (Step 3), which generated `mapped_rows`.  
   - This sequence aligns with the tool descriptions: `map_lines` requires source data (e.g., `source_rows`, derived from `expand_store`).  

2. **Publication Trigger:** Once `mapped_rows` is created, `publish` can be applied directly without intermediate aggregation (`store_totals`) or expansion (`store_expanded`).  
   - Observed in trajectory R05: `mapped_rows` was available by Step 3, and `publish` succeeded immediately.  

**Untested Possibilities:**  
- Could `map_lines` work without `store_expanded`?  
  - **Not ruled out**, but trajectory R05’s success confirms that `expand_store` is sufficient for this task. Other workflows might require additional expansions (e.g., `expand_account` or `expand_period`), but this case does not necessitate them.  

**Evidence Rules Out:**  
- Applying `map_lines` before `index_accounts` or `expand_store` would fail (missing prerequisites).  
- Attempting to publish before `mapped_rows` is generated would result in an invalid submission (as seen in failed episodes where steps were reordered).  

**Alternative Explanations:**  
- The presence of `source_rows` in Step 2 (after `expand_store`) suggests that `expand_store` unlocks source data for mapping, but this is not explicitly stated in tool descriptions.  
- The success of `publish` without `aggregate` implies that `mapped_rows` alone meets the deliverable requirement, even if further aggregation could be optional.  

**Applicability:**  
Valid for tasks requiring `mapped_rows` as the final output, where `account_index` and `store_expanded` are prerequisites. Not universally applicable to all reporting workflows.  

**Citation:** Trajectory R05 (ID: R05) demonstrates the sequence and outcomes.
