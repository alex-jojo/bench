---
name: dependency-r03-r12
description: |
  Provisional Skill: Account Index Prerequisite
---

### Provisional Skill: Account Index Prerequisite

**Observations:**  
In trajectory R12, attempting `index_accounts` immediately voided the candidate after expanding `account` and `period` groups but **without** first attaching the account dictionary via `load_dictionary`. This suggests the `index_accounts` tool requires the dictionary to be attached before processing.

**Supported Rule:**  
To execute `index_accounts` successfully, the `load_dictionary` tool must be applied first to attach the account dictionary to the workbook. This is inferred from the failure to produce `account_index` when `load_dictionary` was omitted.

**Applicability:**  
This rule applies when the target output is `account_index` and the worksheet lacks the `dictionary_attached` state. The failure in R12 confirms that missing this prerequisite voids the candidate.

**Unresolved Cases:**  
- Whether `expand_account` alone (without `load_dictionary`) could suffice for `index_accounts` (untested in this case).  
- If other tools (e.g., `map_lines`) might indirectly satisfy this dependency (not observed here).  

**Cited Evidence:**  
- Trajectory R12: `index_accounts` failed after `expand_account` and `expand_period`, but `load_dictionary` was never called.  
- The `load_dictionary` tool explicitly produces `dictionary_attached`, which is not listed in the initial `starting_stock` or `available_outputs` at the time of failure.
