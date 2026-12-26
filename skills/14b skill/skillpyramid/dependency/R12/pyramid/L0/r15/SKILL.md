---
name: dependency-r12-r15
description: |
  Provisional Skill: Prerequisite Validation for Mapping Operations
---

### Provisional Skill: Prerequisite Validation for Mapping Operations

**Supported Rule:**  
Before applying `map_lines` to assign reporting lines, the worksheet must contain `source_rows` as a prerequisite. The trajectory shows that attempting `map_lines` without this input caused a permanent void (observed in step 4 of R15). This establishes that `source_rows` is a mandatory dependency for `map_lines`.

**Applicability:**  
This rule applies when the required input (`source_rows`) is not present in `available_outputs`. In R15, `source_rows` was missing, and the agent proceeded to `map_lines` anyway, leading to failure. To avoid this, the agent must first ensure `source_rows` is available—likely by expanding a period group (since `period_expanded` was initially missing and expansions unlock nested data).

**Unresolved Cases:**  
- Whether `expand_period` would generate `source_rows` (not explicitly confirmed in the tool descriptions).  
- If alternative paths (e.g., reusing `account_expanded` or `store_expanded`) could indirectly provide `source_rows` without explicit expansion.  

**Evidence-Driven Constraints:**  
- The evidence **rules out** using `map_lines` without `source_rows` (as seen in R15).  
- The evidence **does not rule out** that `expand_period` might be required to unlock `source_rows` (since `period_expanded` was initially missing and expansions are needed for nested groups).  

**Alternative Explanations Preserved:**  
The failure in R15 could have been avoided by first expanding the period group (via `expand_period`) to generate `source_rows`, then proceeding to `map_lines`. This remains untested in the provided trajectory.
