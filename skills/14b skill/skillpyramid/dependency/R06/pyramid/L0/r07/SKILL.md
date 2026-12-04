---
name: dependency-r06-r07
description: |
  Provisional Skill: **Index Accounts → Map Lines → Aggregate → Publish**
---

### Provisional Skill: **Index Accounts → Map Lines → Aggregate → Publish**

**Supported Rules**  
1. **Dependency Order**:  
   - `index_accounts` must precede `map_lines` (as `map_lines` requires `account_index`).  
   - `map_lines` must precede `aggregate` (as `aggregate` requires `mapped_rows`).  
   - `aggregate` produces `store_totals`, the required deliverable for publication.  

2. **Efficiency**:  
   - Completing these three processing steps (indexing, mapping, aggregation) in sequence with no redundant calls achieves the target deliverable in **4 steps**, matching the minimum required (`minimum_total_calls`: 4).  

**Applicability**  
- This sequence applies when the worksheet lacks `account_index`, `mapped_rows`, and `store_totals` but has `source_rows` and `dictionary_attached` (as in trajectory R07).  
- Reuse of pre-existing expansions (`account_expanded`, `period_expanded`, `store_expanded`) avoids unnecessary calls.  

**Unresolved Cases**  
- **Untested Possibilities**: Could alternative orders (e.g., `expand_store` before `map_lines`) also work if prerequisites are met? Not ruled out by this trajectory.  
- **Evidence-Ruled-Out Cases**: Applying `aggregate` before `map_lines` would fail due to missing `mapped_rows` (trajectory R07’s steps confirm this dependency).  

**Caveats**  
- A single trajectory cannot confirm this is the *only* valid sequence. Other paths may exist if prerequisites are satisfied differently.  
- Publication requires `store_totals` but does not depend on `expand_*` operations, which may be optional in some contexts.  

**Observations from R07**  
- `index_accounts` → `map_lines` → `aggregate` → `publish` successfully generated `store_totals` and met the deliverable.  
- No work units were exhausted, and all steps had non-zero process scores.
