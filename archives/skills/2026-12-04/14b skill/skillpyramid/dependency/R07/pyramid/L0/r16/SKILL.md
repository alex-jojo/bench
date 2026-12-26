---
name: dependency-r07-r16
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Index accounts before mapping lines**  
- **Observations**: In trajectory R16, `map_lines` failed after `load_dictionary` succeeded. The `account_index` (produced by `index_accounts`) was never generated, suggesting it was a missing prerequisite for `map_lines`. The evidence rules out `map_lines` being executed without `account_index`, as this caused irreversible failure.  
- **Untested Possibility**: Whether `expand_account` or `expand_period` (already present in starting_stock) would resolve dependencies if `index_accounts` had been applied.  
- **Alternative Explanations**: The failure could also stem from missing `source_rows` (resolved by `expand_store`), but `source_rows` were available when `map_lines` was attempted.  

**Applicability**: This rule applies when `map_lines` is required for deliverables dependent on `account_index`.  
**Unresolved Cases**: No evidence confirms whether `index_accounts` alone suffices for `map_lines` or if additional expansions are needed.  

Cite: Trajectory R16, steps 2–4; terminal outcome `candidate_void` after `map_lines`.
