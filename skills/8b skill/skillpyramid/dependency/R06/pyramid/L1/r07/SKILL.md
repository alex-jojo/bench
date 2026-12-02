---
name: dependency-r06-r07
description: |
  Provisional Skill: Store Totals Generation via Sequential Processing with Direct Group Expansion
---

### Provisional Skill: Store Totals Generation via Sequential Processing with Direct Group Expansion

**Supported Rules:**  
1. **Necessary Sequence:** To produce `store_totals`, the worksheet must first expand the store group using `direct-group-expansion`, then execute `index_accounts` (to create `account_index`), followed by `map_lines` (to generate `mapped_rows`), and finally `aggregate` (to derive `store_totals`). This sequence is required to satisfy dependencies:  
   - `aggregate` depends on `mapped_rows` (from `map_lines`) and `account_index` (from `index_accounts`).  
   - `map_lines` requires `source_rows` (supplied in `starting_stock`) and `dictionary_attached` (supplied in `starting_stock`).  
   - `index_accounts` is mandatory to link accounts to supplier records.  

2. **Publication Trigger:** Once `store_totals` is generated, `publish` must be called immediately to submit the deliverable. The trajectory confirms that publication is valid only when all required outputs (`store_totals`, `account_expanded`, `period_expanded`, `store_expanded`) are present.  

**Applicability:**  
This sequence applies to work orders requiring `store_totals` as the deliverable, provided the starting stock includes `source_rows`, `dictionary_attached`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  

**Unresolved Cases:**  
- **Alternative Orders:** The trajectory does not test whether omitting `index_accounts` or `map_lines` could produce `store_totals` via other means (e.g., direct aggregation of `source_rows`). Such possibilities remain untested.  
- **Prerequisite Conflicts:** If `aggregate` is attempted before `map_lines`, the tool would fail (as `mapped_rows` is a prerequisite). This is ruled out by the trajectory’s success, but the evidence does not confirm whether other missing prerequisites (e.g., unexpanded groups) would also cause failure.  

**Citation:**  
Trajectory `R07` demonstrates the optimal 4-call sequence (`index_accounts`, `map_lines`, `aggregate`, `publish`) achieving `task_success` with `success_and_optimal` status. This validates the necessity of the sequence but does not generalize to all scenarios.
