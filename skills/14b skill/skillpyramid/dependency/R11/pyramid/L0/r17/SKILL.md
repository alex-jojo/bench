---
name: dependency-r11-r17
description: |
  Provisional Skill: **Map Lines After Indexing Accounts**
---

### Provisional Skill: **Map Lines After Indexing Accounts**

**Observations:**  
- The trajectory shows that `index_accounts` was successfully applied, producing `account_index` (confirmed in step 2).  
- The attempt to use `aggregate` failed (step 4), likely due to a missing prerequisite. The `aggregate` tool requires `mapped_rows` (as per the dependency chain: `source_rows` → `mapped_rows` → `store_totals`).  
- The required deliverable (`mapped_rows`) was never explicitly produced, and the episode ended with `task_success: false`.  

**Supported Rules:**  
1. **`index_accounts` must precede `map_lines`**: The `account_index` is required to assign reporting lines to source accounts (step 2 confirms `account_index` is available before any mapping attempt).  
2. **`aggregate` depends on `mapped_rows`**: The failed `aggregate` call (step 4) indicates the tool cannot be used without `mapped_rows`, which was not generated in this trajectory.  

**Untested Possibility:**  
- Whether `map_lines` alone (without aggregation) satisfies the deliverable. The work order targets "reporting-line detail," which may only require `mapped_rows`, not `store_totals`.  

**Unresolved Cases:**  
- The trajectory does not confirm if `map_lines` was ever attempted. The failure to publish suggests the deliverable was incomplete, but it is unclear whether this was due to missing `mapped_rows` or an unnecessary `aggregate` call.  

**Cited Trajectory:**  
- **R17**: `index_accounts` succeeded, but `aggregate` failed due to missing prerequisites. The required `mapped_rows` were never produced.
