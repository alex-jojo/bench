---
name: dependency-r06-r19
description: |
  Provisional Skill: **Ensure Required Outputs Are Generated Before Publication**
---

### Provisional Skill: **Ensure Required Outputs Are Generated Before Publication**

**Supported Rules:**  
1. **Dependency Check:** Publish only after all required outputs (e.g., `account_index`) are explicitly generated via their designated tools (e.g., `index_accounts`).  
2. **Tool Order:** Critical steps like `index_accounts` must precede publication to avoid incomplete deliverables.  

**Applicability:**  
- **Valid in:** Work orders requiring structured output chains (e.g., `account_index` for batch linkage).  
- **Excluded:** Scenarios where outputs are implicitly derived or where publication is conditional on external factors (not toolchain completeness).  

**Unresolved Cases:**  
- **Alternative Path:** Could `map_lines` or `aggregate` indirectly fulfill the `account_index` requirement? **Evidence Rules Out:** No—`account_index` is explicitly produced by `index_accounts`, and the trajectory failed due to its absence.  
- **Tool Reordering:** Could `expand_store` be deferred? **Untested:** The trajectory’s failure suggests premature publication, but tool order flexibility might exist in other contexts.  

**Citation:**  
- **Trajectory R19** demonstrates that omitting `index_accounts` (step 4) led to a rejected publication, confirming the necessity of explicit output generation.  
- **Observation:** The `account_index` was never created, violating the requirement to deliver it.  

**Note:** A single failure does not establish a universal rule, but this case underscores the importance of verifying output completeness before finalizing.
