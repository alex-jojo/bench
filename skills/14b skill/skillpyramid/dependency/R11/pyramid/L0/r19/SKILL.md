---
name: dependency-r11-r19
description: |
  Provisional Skill: Indexing Accounts for Batch Delivery
---

### Provisional Skill: Indexing Accounts for Batch Delivery

**Supported Rule**:  
To deliver the batch index (`account_index`), the `index_accounts` tool **must be applied** after ensuring the worksheet contains `account_expanded` (already in starting_stock). This step is **required** for publication, as evidenced by the failed attempt in trajectory **R19** where `index_accounts` was never called, and the required output `account_index` was missing.

**Applicability**:  
- **Confirmed Prerequisite**: `account_expanded` is present in starting_stock (per the work order).  
- **Critical Missing Step**: Trajectory **R19** failed because `index_accounts` was not invoked, directly preventing the generation of `account_index`.  
- **Publication Dependency**: The `publish` tool rejected the worksheet due to incomplete required outputs, confirming that `account_index` is a mandatory deliverable.

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: Expanding periods (`expand_period`) or inspecting the worksheet does **not** substitute for `index_accounts` (trajectory R19’s steps failed despite these actions).  
- **Unconfirmed**: Whether `load_dictionary` or `map_lines` are prerequisites for `index_accounts` (not tested in this trajectory).  

**Alternative Explanations**:  
- The supplier’s batch might already contain implicit indexing, but the trajectory shows no evidence of this.  
- The `account_expanded` state might require further processing (e.g., dictionary attachment), but this is not explicitly mandated by the tool descriptions.  

**Actionable Insight**:  
Always invoke `index_accounts` when `account_expanded` is present and `account_index` is a required output. Avoid redundant expansions (e.g., `expand_period`) unless explicitly needed for downstream operations.
