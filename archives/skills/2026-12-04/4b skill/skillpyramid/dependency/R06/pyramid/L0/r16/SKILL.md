---
name: dependency-r06-r16
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that applying `map_lines` when the required output is `store_totals` (produced by `aggregate`) leads to a candidate void, ruling out this approach. The evidence confirms that `map_lines` is incompatible with the deliverable's requirement for aggregated totals.  

**Observed Rules:**  
1. **`map_lines` is invalid for this deliverable**: The attempt to use `map_lines` (step 4) resulted in a candidate void, confirming it cannot produce `store_totals` as required.  
2. **`aggregate` is the correct tool for `store_totals`**: The required output (`store_totals`) is explicitly tied to the `aggregate` tool, which was not used in this trajectory.  

**Untested Possibility:**  
Whether `aggregate` can be applied directly without prior `map_lines` (e.g., if `source_rows` are already mapped) remains untested. The trajectory did not attempt this path, leaving it as an unresolved case.  

**Alternative Explanation:**  
The failure of `map_lines` might stem from missing prerequisites (e.g., unexpanded `account` or `period` groups), but the trajectory’s `available_outputs` after step 3 included `account_expanded` and `period_expanded`, suggesting these were present. Thus, the failure is more likely due to `map_lines`’s incompatibility with the deliverable’s goal, not missing data.  

**Applicability:**  
This skill applies to work orders requiring `store_totals` as the deliverable, where `map_lines` should be avoided in favor of `aggregate`.
