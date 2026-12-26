---
name: dependency-r11-r04
description: |
  Provisional Skill: Index Accounts for Account Index Delivery
---

### Provisional Skill: Index Accounts for Account Index Delivery

**Supported Rule**:  
When the required deliverable is the `account_index` (as in work order `ledger-r11-training-04`), the `index_accounts` tool must be applied to generate the output. This is confirmed by the trajectory where `index_accounts` was the only processing step needed to fulfill the target, followed by publication.

**Applicability**:  
- **Observations**: The trajectory establishes that `index_accounts` produces `account_index` directly (step 2). Inspection confirmed the output was available before publication (step 3).  
- **Untested Possibility**: Other operations (e.g., `expand_account`, `map_lines`) might be prerequisites in different configurations, but this case does not require them.  
- **Evidence-Ruled-Out Cases**: Operations like `aggregate` or `load_dictionary` are unnecessary here, as their outputs (`store_totals`, `dictionary_attached`) were already present in the starting stock or irrelevant to the target.

**Unresolved Cases**:  
This example does not confirm whether `index_accounts` always requires prior expansions (e.g., `expand_account`) or if the `dictionary_attached` state affects its execution. Alternative explanations (e.g., `dictionary_attached` preloaded necessary mappings) remain plausible but untested here.

**Cited Trajectory**:  
- **ID**: R04  
- **Key Observations**:  
  - `index_accounts` completed successfully (step 2), producing `account_index`.  
  - Publication succeeded after confirming `account_index` was available (step 4).  
  - No expansions or mappings were required for this task.
