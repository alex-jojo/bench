---
name: dependency-r02-r15
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
After indexing accounts, mapping lines must be performed before aggregation to produce `store_totals`. The observed failure of `map_lines` in trajectory R15 suggests that this step requires additional prerequisites (e.g., proper data alignment or validation) not explicitly confirmed in the evidence.  

**Observed Conditions:**  
- `index_accounts` was successfully applied, producing `account_index`.  
- `map_lines` was attempted but resulted in a `candidate_void`, ending the order.  
- `aggregate` was not executed, leaving `store_totals` unproduced.  

**Tested vs. Ruled-Out Possibilities:**  
- **Ruled Out:** Mapping lines (`map_lines`) can be applied without prior expansion of periods/stores, as `period_expanded` and `store_expanded` were already in the starting stock.  
- **Untested:** The failure of `map_lines` may stem from incorrect data alignment (e.g., mismatched reporting lines) or missing validation steps, which the evidence does not resolve.  

**Alternative Explanations:**  
- The `map_lines` failure could result from an invalid configuration of the dictionary (`dictionary_attached`) or unprocessed source rows.  
- The order of operations (e.g., `map_lines` before `aggregate`) may be invalid without further validation, though this is not definitively proven by the trajectory.  

**Rules Supported:**  
- `map_lines` must precede `aggregate` to generate `store_totals`.  
- `index_accounts` is a prerequisite for `map_lines` in this context.  

**Unresolved Cases:**  
- The exact cause of the `map_lines` failure remains unclear, requiring further testing with additional data or validation steps.
