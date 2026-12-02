---
name: dependency-r03-r11
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The tool `expand_account` cannot be used in this instance to produce `account_expanded` without violating the "single-use" processing constraint, as its application voids the candidate and ends the order.  

**Observations Establish:**  
- The `expand_account` step (step 4) resulted in a **candidate void** (`irreversible_failure`: true), terminating the work order.  
- The required output `account_expanded` was not achieved, as the operation failed.  
- The `account_index` (produced in step 3) and `dictionary_attached` (produced in step 2) were valid but insufficient to enable `expand_account`.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Ruled-Out:** `expand_account` could succeed if the account group was exposed and prerequisites were met. However, the trajectory confirms it failed, indicating the conditions for its use were not satisfied.  
- **Untested:** Alternative tools (e.g., `aggregate` or `map_lines`) might produce `account_expanded` indirectly, but the required output is explicitly tied to `expand_account` in the work order.  

**Unresolved Case:**  
The failure of `expand_account` may stem from an unexposed account group or missing dependencies (e.g., `source_rows` not materialized), but the trajectory does not confirm this. The skill assumes the tool’s failure is due to invalid application, not a missing prerequisite.  

**Rules Applied:**  
- `expand_account` voids the candidate on failure.  
- `publish` is only valid when the worksheet meets the required output (`account_expanded`).  
- Single-use processing prevents reapplying tools already performed.  

**Trajectory ID:** R11  
**Key Step:** Step 4 (`expand_account`) caused termination.
