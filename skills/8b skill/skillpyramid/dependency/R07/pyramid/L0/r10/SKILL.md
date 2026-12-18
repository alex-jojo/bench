---
name: dependency-r07-r10
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Mapping Requires Expansion and Indexing**  
To generate `mapped_rows`, the worksheet must first expand account and store groups (`account_expanded`, `store_expanded`), create an account index (`account_index`), and then apply `map_lines`. This sequence is necessary when `mapped_rows` is not pre-existing.  

### Observations:  
- **Established**: The trajectory (R10) successfully produces `mapped_rows` via `map_lines` after `account_expanded`, `account_index`, and `store_expanded` are available.  
- **Untested Possibility**: Could `period_expanded` (already present in starting_stock) influence mapping? The evidence does not rule this out, as the trajectory did not use it.  
- **Ruled Out**: Expanding period or other groups is unnecessary here, as the deliverable was achieved without them.  

### Applicability:  
This rule applies when `mapped_rows` is required and the prerequisites (`account_expanded`, `account_index`, `store_expanded`) are missing. It does not apply if `mapped_rows` is already available or if alternative grouping expansions (e.g., period) are explicitly needed.  

### Unresolved Cases:  
- Whether `period_expanded` is a redundant or required step in other contexts.  
- If `account_index` can be bypassed in scenarios where account mappings are pre-defined.  

**Citation**: Trajectory R10 demonstrates the sequence’s validity, but alternative paths remain possible.
