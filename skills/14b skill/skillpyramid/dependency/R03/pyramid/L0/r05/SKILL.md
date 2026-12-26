---
name: dependency-r03-r05
description: |
  Provisional Skill: *Index Accounts, Expand Period, Map Lines, Publish*
---

### Provisional Skill: *Index Accounts, Expand Period, Map Lines, Publish*

**Supported Rule**:  
To deliver `mapped_rows` (reporting-line detail), first generate an `account_index` via `index_accounts`, then open `source_rows` via `expand_period`, and apply `map_lines` to assign reporting lines. Publish once `mapped_rows` is available.  

**Applicability**:  
This sequence succeeded in trajectory **R05** where:  
- `index_accounts` provided the account index (prerequisite for mapping).  
- `expand_period` unlocked `source_rows` (original postings).  
- `map_lines` directly produced the required `mapped_rows`.  
- Publication was valid after fulfilling the deliverable.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` or `expand_store` also unlock prerequisites? Not ruled out here.  
- **Evidence-Ruled-Out**: No need for `aggregate` or `load_dictionary` in this case, as `store_totals` and `dictionary_attached` were already in starting_stock.  

**Alternative Explanations**:  
Other tool orders (e.g., reordering `expand_period` and `index_accounts`) might work if dependencies are met, but this trajectory confirms the efficacy of the above sequence.  

**Cited Evidence**: Trajectory R05 (steps 1–4).
