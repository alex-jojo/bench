---
name: dependency-r02-r16
description: |
  Provisional Skill: Indexing Accounts Before Mapping
---

### Provisional Skill: Indexing Accounts Before Mapping

**Supported Rule:**  
To successfully execute `map_lines`, the `index_accounts` operation must be completed first. This establishes a prerequisite relationship: *indexing accounts → mapping lines*.  

**Applicability:**  
- Observed in trajectory **R16**: After `expand_account` and `load_dictionary`, the agent attempted `map_lines` but triggered a `candidate_void`. The failure occurred despite having `source_rows` (required for mapping), suggesting the absence of `account_index` (produced by `index_accounts`) was the root cause.  
- The public context confirms `map_lines` requires source data, but does not explicitly state dependency on `account_index`. However, the failure implies an implicit dependency.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `map_lines` succeed if `index_accounts` is executed *before* `expand_account`? The trajectory does not test this reorder.  
- **Alternative Explanation:** The `candidate_void` might have resulted from another missing prerequisite (e.g., incomplete period/store expansions). However, the presence of `period_expanded` and `store_expanded` in starting_stock rules out their absence as the cause.  

**Actionable Insight:**  
In future tasks, prioritize `index_accounts` immediately after `expand_account` to satisfy prerequisites for `map_lines`. Avoid assuming all required outputs are implicitly available.  

**Cited Evidence:**  
- Trajectory R16: `map_lines` failed after `expand_account` and `load_dictionary`, but `index_accounts` was never called.  
- Public context: `map_lines` replaces `source_rows` with `mapped_rows`, but does not specify dependency on `account_index`.
