---
name: dependency-r06-r16
description: |
  Provisional Skill: **Prerequisite Ordering for Mapping and Aggregation**
---

### Provisional Skill: **Prerequisite Ordering for Mapping and Aggregation**

**Supported Rule**:  
`map_lines` requires `account_index` as a prerequisite. If `account_index` is not present, invoking `map_lines` will void the candidate, as observed in trajectory R16 (step 4). This rules out the possibility of executing `map_lines` independently of `index_accounts`.  

**Applicability**:  
This rule applies when the target deliverable depends on mapped rows (`mapped_rows`) and store totals (`store_totals`). It is critical to first execute `index_accounts` to establish the batch index linking source accounts to supplier records before invoking `map_lines`.  

**Unresolved Cases**:  
- **Alternative Explanation**: Could `map_lines` have succeeded if `account_expanded` (already present) was used instead of `account_index`? The evidence does not confirm this, as the failure occurred during `map_lines`, and `account_expanded` is not explicitly tied to the mapping process in tool descriptions.  
- **Untested Possibility**: If `index_accounts` is skipped and `map_lines` is executed with incomplete data, the outcome may vary depending on external data dependencies not captured in the trajectory.  

**Observations**:  
- Trajectory R16 failed at step 4 due to a voided candidate after `map_lines`, despite `dictionary_attached` (from `load_dictionary`) being present.  
- `account_index` was initially missing (listed in `initially_missing_outputs`) and never executed, confirming its necessity as a prerequisite for `map_lines`.  

**Conclusion**:  
The sequence `index_accounts → map_lines → aggregate` is mandatory for success. Deviating from this order risks voiding the candidate, as demonstrated in R16.
