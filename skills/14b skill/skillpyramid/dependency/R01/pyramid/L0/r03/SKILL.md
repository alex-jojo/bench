---
name: dependency-r01-r03
description: |
  Provisional Skill: **Expand Account Group for Materializing Source Accounts**
---

### Provisional Skill: **Expand Account Group for Materializing Source Accounts**

**Supported Rule**:  
If the required output is `account_expanded` (as in this task), the critical step is to apply the `expand_account` tool. This action directly produces the needed output (`account_expanded`) and satisfies the work order's target of materializing original source account codes. The trajectory confirms this: after `expand_account` was executed, `account_expanded` appeared in `available_outputs`, enabling successful publication.

**Applicability**:  
This rule applies when the deliverable explicitly requires `account_expanded` and no prior processing has already generated it. The trajectory shows that expanding the account group is both necessary and sufficient for this goal, as other expansions (e.g., `expand_period`, `expand_store`) were not required to complete the task.

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` be skipped if other operations (e.g., `map_lines` or `index_accounts`) indirectly generate `account_expanded`? The evidence does not rule this out but also does not confirm it.  
- **Alternative Order**: The trajectory expanded `period` and `store` first, but the public instructions allow reordering independent operations. It is unclear whether `expand_account` could have been the first step.  

**Evidence Summary**:  
- **Confirmed**: `expand_account` → `account_expanded` (Trajectory R03, Step 3).  
- **Ruled Out**: No need for `map_lines` or `index_accounts` in this case, as the deliverable did not require `mapped_rows` or `account_index`.  

**Note**: A single trajectory cannot establish universal rules (e.g., "always expand account first"), but this case strongly supports `expand_account` as the key action for `account_expanded`-based deliverables.
