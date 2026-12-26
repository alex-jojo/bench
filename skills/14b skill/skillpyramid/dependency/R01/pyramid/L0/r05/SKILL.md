---
name: dependency-r01-r05
description: |
  Provisional Skill: Mapping Source Rows to Reporting Lines
---

### Provisional Skill: Mapping Source Rows to Reporting Lines

**Supported Rule**:  
When the required deliverable is *mapped_rows* and the starting_stock includes `account_index`, `period_expanded`, and `store_expanded`, the necessary steps are:  
1. **Load the account dictionary** (`load_dictionary`) to attach mapping definitions.  
2. **Expand the account group** (`expand_account`) to expose `source_rows`.  
3. **Map lines** (`map_lines`) to assign reporting lines to `source_rows`, producing `mapped_rows`.  
4. **Publish** immediately if `mapped_rows` satisfies the deliverable.  

**Applicability**:  
This sequence works when:  
- `source_rows` are not already available in starting_stock.  
- No aggregation (`store_totals`) is required for the deliverable.  
- The account dictionary is explicitly needed for mapping.  

**Observations from R05**:  
- `load_dictionary` and `expand_account` unlocked `source_rows`, enabling `map_lines`.  
- Publication succeeded after 4 calls, meeting the minimum required steps.  

**Untested Possibilities**:  
- If `source_rows` are already present in starting_stock, skipping `expand_account` might reduce calls.  
- If `aggregate` is required later, this sequence would need reordering.  

**Evidence-Ruled-Out Cases**:  
- No need to call `expand_period` or `aggregate` when the deliverable is solely `mapped_rows`.  
- Reusing `account_index` from starting_stock avoids redundant indexing.  

**Alternative Explanations**:  
Other trajectories might require `index_accounts` if `account_index` is missing, or `load_dictionary` might be optional if mappings are implicit. This rule applies only to cases where the starting_stock and deliverable match R05's conditions.
