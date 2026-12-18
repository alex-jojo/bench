---
name: dependency-r06-r17
description: |
  Provisional Skill:
---

### Provisional Skill:  
**When the target output is `mapped_rows`, perform `map_lines` after `index_accounts` to assign reporting lines, avoiding unnecessary use of `aggregate` unless grouping totals are explicitly required.**  

### Observations:  
1. **Supported Rule**:  
   - The trajectory shows that `index_accounts` (step 2) was successfully applied, producing `account_index`. This is a prerequisite for `map_lines`, which generates `mapped_rows` (the required deliverable).  
   - However, the subsequent use of `aggregate` (step 4) caused the candidate to be voided, as `aggregate` produces `store_totals`, which is unrelated to the target `mapped_rows`. This indicates that `aggregate` was inappropriately applied here.  

2. **Untested Possibility**:  
   - The trajectory did not attempt `map_lines` after `index_accounts`, which could have fulfilled the requirement for `mapped_rows` without invalidating the workflow. This suggests that `map_lines` might have been the correct next step, but it was not executed in this case.  

3. **Evidence Rules Out**:  
   - Using `aggregate` when `mapped_rows` is the target output is invalid, as it introduces an unrelated output (`store_totals`) and voids the candidate. This confirms that `aggregate` is not required for this deliverable.  

### Alternative Explanations:  
- The failure could also stem from insufficient work units or incorrect ordering of operations, but the trajectory’s terminal state explicitly attributes the failure to the `aggregate` step voiding the candidate.  
- The absence of `map_lines` in the tool order may reflect a design limitation or an untested path, but the evidence confirms that `aggregate` was misapplied.  

### Applicability:  
This skill applies specifically to workflows requiring `mapped_rows` as the deliverable. It does not generalize to cases where `store_totals` or other aggregated outputs are explicitly needed.
