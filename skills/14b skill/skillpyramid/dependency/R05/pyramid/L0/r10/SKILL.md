---
name: dependency-r05-r10
description: |
  Provisional Skill: Reporting Line Assignment Workflow
---

### Provisional Skill: Reporting Line Assignment Workflow

**Supported Rules:**  
- To deliver original postings with reporting lines assigned (`mapped_rows`), **expand_period**, **load_dictionary**, **expand_store**, and **map_lines** must be executed in sequence.  
- **load_dictionary** is required to attach the account dictionary before mapping.  
- **expand_store** unlocks `source_rows`, a prerequisite for **map_lines**.  
- **expand_period** and **expand_store** are necessary to resolve grouping keys for later aggregation (if needed).  

**Applicability:**  
- This sequence applies when the work order targets `mapped_rows` and the starting stock includes `account_expanded`/`account_index` (no need to expand accounts).  
- **publish** is valid only after `mapped_rows` is available.  

**Unresolved Cases:**  
- No evidence confirms whether **expand_period** is strictly necessary or if **expand_store** alone suffices for `source_rows`.  
- Alternative paths (e.g., reordering expansions) are untested.  

**Cited Trajectory:**  
- **R10** successfully used this sequence with 5 calls (optimal).  
- Observations: `source_rows` emerged after **expand_store**, and `mapped_rows` was produced directly by **map_lines**.  

**Untested Possibilities:**  
- Could **load_dictionary** be deferred until after **map_lines**?  
- Might **aggregate** be bypassed if `store_totals` are not required?  

**Evidence-Ruled-Out Cases:**  
- Redundant calls to **expand_account** (already in starting stock) would void the candidate.  
- Applying **map_lines** before **expand_store** would fail due to missing `source_rows`.
