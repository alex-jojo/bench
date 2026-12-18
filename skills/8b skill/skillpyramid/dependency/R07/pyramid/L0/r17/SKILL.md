---
name: dependency-r07-r17
description: |
  Provisional Skill:
---

### Provisional Skill:  
**"If the required output is `mapped_rows`, then `map_lines` must be executed before `aggregate` to avoid premature aggregation. Applying `aggregate` without first producing `mapped_rows` voids the candidate, as evidenced by trajectory R17."**

---

### Observations & Rulings:  
1. **Established Rule**:  
   - The task requires `mapped_rows` (assigning reporting lines to source accounts).  
   - In trajectory R17, `map_lines` was **not** executed before `aggregate`, leading to a failed attempt to produce `store_totals` (via `aggregate`). This action voided the candidate, as the prerequisite `mapped_rows` was missing.  

2. **Ruled Out Possibility**:  
   - Using `aggregate` **before** `map_lines` is invalid for this task. The failure in R17 confirms that `aggregate` depends on `mapped_rows` (or its prerequisites) being available.  

3. **Unresolved Case**:  
   - **Possibility**: Could `aggregate` be valid in scenarios where `mapped_rows` is already present?  
   - **Alternative**: The task might require `aggregate` only if grouping by store is needed, but this is untested here. The evidence only shows that premature use of `aggregate` fails.  

---

### Applicability:  
- **Valid in**: Workflows where `map_lines` is completed before `aggregate`.  
- **Invalid in**: Workflows where `aggregate` is used without ensuring `mapped_rows` is available.  
- **Caveat**: This rule applies to the specific task requiring `mapped_rows`; other tasks might have different dependencies.  

**Trajectory Reference**: R17 (failed due to premature `aggregate` call).
