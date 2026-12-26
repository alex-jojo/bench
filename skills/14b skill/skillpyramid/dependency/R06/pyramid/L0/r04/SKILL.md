---
name: dependency-r06-r04
description: |
  Provisional Skill: Account Index Handoff
---

### Provisional Skill: Account Index Handoff

**Supported Rule:**  
When the deliverable requires the `account_index` output, **invoke `index_accounts`** after confirming the account dictionary is attached (via `load_dictionary` or `starting_stock`). This directly produces the required `account_index`, enabling publication without additional steps.

**Applicability:**  
- **Trajectory ID:** R04  
- **Observations:**  
  - `index_accounts` successfully generated `account_index` (required output) in Step 2.  
  - `dictionary_attached` was present in `starting_stock`, satisfying prerequisites.  
  - No expansions (`expand_account`, `expand_period`, etc.) or mapping (`map_lines`) were needed, as they are irrelevant to index generation.  

**Untested Possibility:**  
Whether `load_dictionary` must be explicitly called if `dictionary_attached` is not in `starting_stock` (e.g., if the dictionary is missing initially). This case is not ruled out by the evidence but also not tested here.  

**Unresolved Cases:**  
- Scenarios where the account dictionary is missing and requires `load_dictionary` before `index_accounts`.  
- Whether `inspect` steps are strictly necessary or optional for verifying prerequisites.  

**Alternative Explanations Preserved:**  
The trajectory did not test dependencies between `dictionary_attached` and `index_accounts` beyond confirming their coexistence. Other workflows might require `load_dictionary` explicitly if the dictionary is not pre-attached.
