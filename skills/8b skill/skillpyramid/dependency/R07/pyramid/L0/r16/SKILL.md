---
name: dependency-r07-r16
description: |
  Provisional Skill: **Mapping Lines Requires Account Index**
---

### Provisional Skill: **Mapping Lines Requires Account Index**

**Supported Rule**:  
`map_lines` depends on the presence of `account_index` as a prerequisite. Without it, attempting to map lines voids the candidate, as observed in trajectory R16.

**Applicability**:  
This rule applies when the target deliverable includes mapped rows (`mapped_rows`) and the `account_index` is not already available in the worksheet. It is critical to perform `index_accounts` before `map_lines` to avoid irreversible failures.

**Unresolved Cases**:  
- **Alternative Prerequisite**: The failure in R16 could also stem from missing `source_rows` (initially missing in starting_stock). However, the terminal outcome explicitly rules out this possibility, as `source_rows` were listed as initially missing, and the failure was tied to the candidate being voided during `map_lines`.  
- **Tool Order Flexibility**: The trajectory’s listed tool order includes `index_accounts` but does not execute it. This suggests the tool order is not strictly enforced, but the dependency on `account_index` remains untested in other contexts.

**Citation**:  
Trajectory R16 (step 4) demonstrates that omitting `account_index` leads to a voided candidate, confirming the dependency. The failure does not support an "always" or "never" rule but establishes a necessary condition for `map_lines`.
