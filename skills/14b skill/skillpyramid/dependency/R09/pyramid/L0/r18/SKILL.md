---
name: dependency-r09-r18
description: |
  Provisional Skill: Expand Account Group for Required Output
---

### Provisional Skill: Expand Account Group for Required Output

**Supported Rule**:  
When the required deliverable is `account_expanded` (as in trajectory R18), the `expand_account` tool must be applied to materialize source account codes. This is necessary even if other expansions (e.g., `expand_store`, `expand_period`) are performed, as they do not fulfill the specific requirement for `account_expanded`.

**Applicability**:  
- **Prerequisites**: The worksheet must already include `account_index` and `dictionary_attached` (from starting_stock in R18).  
- **Action**: Use `expand_account` to generate `account_expanded` before publishing.  
- **Observation**: In R18, the failed publication occurred because `account_expanded` was never produced, despite completing `expand_store` and `expand_period`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` be bypassed if `account_expanded` is already present in starting_stock? (Not confirmed here.)  
- **Evidence-Ruled-Out Possibility**: Expanding store/period groups alone (as in R18) is insufficient to meet the `account_expanded` deliverable.  

**Trajectory Reference**:  
- R18: `expand_account` was never called, leading to a failed publication despite completing other expansions. The required output `account_expanded` was missing from available_outputs at termination.  

**Alternative Explanations**:  
- If `account_expanded` were already in starting_stock, `expand_account` might be skipped. However, this case explicitly requires it, per the work order.
