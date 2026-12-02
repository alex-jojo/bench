---
name: dependency-r01-r06
description: |
  Provisional Skill: **Index, Load, Map, Publish for Reporting-Line Detail**
---

### Provisional Skill: **Index, Load, Map, Publish for Reporting-Line Detail**

#### Supported Rule:
When the deliverable requires **mapped_rows** (e.g., "Reporting-line detail"), the necessary steps are:  
1. **Index accounts** (`index_accounts`) to link source accounts to supplier records.  
2. **Load the dictionary** (`load_dictionary`) to attach the account dictionary to the workbook.  
3. **Map lines** (`map_lines`) to assign reporting lines to source postings.  
4. **Publish** (`publish`) once `mapped_rows` is available.  

This sequence was confirmed in trajectory **R06**, where these steps completed the task in 4 calls (optimal) with no voided operations.  

---

#### Applicability:  
- **Required Output**: `mapped_rows` (not `store_totals` or other outputs).  
- **Initial State**: Starting stock includes `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  
- **Dependencies**:  
  - `index_accounts` and `load_dictionary` must precede `map_lines` (as observed in R06).  
  - No expansions (`expand_account`, `expand_period`, `expand_store`) were needed, as they were already in starting stock.  

---

#### Unresolved Cases:  
- **Alternative Orders**: Could `load_dictionary` precede `index_accounts`? Not ruled out here (trajectory R06 does not test this).  
- **Unnecessary Steps**: If `aggregate` were required for `store_totals`, it would need to follow `map_lines` (but this case did not require it).  
- **Missing Prerequisites**: If starting stock lacked expanded groups, expansions would be mandatory before mapping.  

---

#### Key Observations from R06:  
- `index_accounts` and `load_dictionary` created prerequisites for `map_lines`.  
- Publication succeeded only after `mapped_rows` was produced.  
- No work units were exhausted, ensuring all steps completed.  

This skill applies to tasks with identical starting stock and deliverables but does not generalize to cases requiring aggregation or different initial states.
