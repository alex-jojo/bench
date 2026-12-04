---
name: dependency-r05-r07
description: |
  Provisional Skill: Store Total Generation Workflow
---

### Provisional Skill: Store Total Generation Workflow

**Supported Rule:**  
When the required output is `store_totals` and the starting_stock includes `account_expanded`, `period_expanded`, `store_expanded`, `source_rows`, and `account_index`, the necessary steps are:  
1. **Load dictionary** (`load_dictionary`) to attach the account dictionary.  
2. **Map lines** (`map_lines`) to assign reporting lines to postings.  
3. **Aggregate** (`aggregate`) to produce `store_totals`.  
4. **Publish** (`publish`) to submit the deliverable.  

**Applicability:**  
This sequence succeeded in trajectory **R07** with 4 optimal calls, leveraging pre-existing expansions and avoiding redundant operations like `expand_account` or `index_accounts`. The evidence confirms that `load_dictionary` is required to prepare data for `map_lines`, and `aggregate` directly fulfills the deliverable.  

**Unresolved Cases:**  
- **Untested possibilities:** Whether `load_dictionary` is always required if `account_index` is present (trajectory R07 assumes it is).  
- **Alternative paths:** If `account_expanded` or `source_rows` were missing from starting_stock, expansions or prerequisite steps might be necessary.  

**Evidence Rules Out:**  
- Redundant expansions (`expand_account`, `expand_period`, `expand_store`) in this context, as their outputs were already in starting_stock.  
- Direct publication without `aggregate`, as `store_totals` was not present initially.  

**Caveat:**  
A single example cannot confirm universal rules. This workflow assumes starting_stock completeness and may not generalize to cases with missing prerequisites.
