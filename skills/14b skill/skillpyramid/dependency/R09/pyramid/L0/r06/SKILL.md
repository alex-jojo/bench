---
name: dependency-r09-r06
description: |
  Provisional Skill: **Index, Load, Map, Publish Sequence for Reporting-line Detail**
---

### Provisional Skill: **Index, Load, Map, Publish Sequence for Reporting-line Detail**

**Supported Rule**:  
When the required deliverable is *mapped_rows* (assigning reporting lines to postings), the necessary steps are:  
1. **Index accounts** (`index_accounts`) to link source accounts to supplier records.  
2. **Load the dictionary** (`load_dictionary`) to attach the account dictionary to the workbook.  
3. **Map lines** (`map_lines`) to assign reporting lines to source postings.  
4. **Publish** (`publish`) once `mapped_rows` is available.  

**Applicability**:  
This sequence applies when:  
- `source_rows` is present (as in starting_stock).  
- `account_index` and `dictionary_attached` are prerequisites for `map_lines`.  
- No prior expansions (e.g., `account_expanded`, `period_expanded`) are required for mapping.  

**Observations from Trajectory R06**:  
- `index_accounts` and `load_dictionary` were required to enable `map_lines`.  
- `map_lines` produced `mapped_rows`, satisfying the deliverable.  
- Publication succeeded after these steps, confirming the workflow.  

**Untested Possibilities**:  
- Could `map_lines` bypass `index_accounts` if `account_index` was pre-existing? (Not ruled out here.)  
- Might `load_dictionary` be optional if the dictionary was already attached? (Ruled out here, as `dictionary_attached` was initially missing.)  

**Reservations**:  
This rule is provisional and specific to this instance. Alternative paths (e.g., reusing prior expansions or pre-indexed data) may exist in other cases.
