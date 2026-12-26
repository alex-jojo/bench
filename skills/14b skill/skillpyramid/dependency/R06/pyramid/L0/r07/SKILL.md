---
name: dependency-r06-r07
description: |
  Provisional Skill: Store Close Schedule Processing
---

### Provisional Skill: Store Close Schedule Processing

**Supported Rule**:  
When the deliverable requires `store_totals` and the starting_stock lacks `account_index` and `mapped_rows`, the sequence **index_accounts → map_lines → aggregate → publish** is a valid path to completion. This was confirmed in trajectory **R07**, where these steps produced the required output with optimal call efficiency (4/4 steps).

**Applicability**:  
- **Prerequisites**: Starting_stock must include `source_rows`, `account_expanded`, `period_expanded`, `store_expanded`, and `dictionary_attached` (as in R07).  
- **Unresolved Cases**: Whether alternative sequences (e.g., reordering expansions or using `inspect` earlier) could achieve the same result with fewer work units.  

**Evidence-Driven Exclusions**:  
- **Ruled Out**: The need for `expand_account`, `expand_period`, or `expand_store` in this case, as their outputs were already in starting_stock.  
- **Untested Possibility**: Whether `load_dictionary` or `inspect` could be omitted if `dictionary_attached` is guaranteed by the supplier.  

**Alternative Explanations**:  
- If `account_index` or `mapped_rows` were pre-existing, skipping `index_accounts` or `map_lines` might be valid. However, this case does not test such scenarios.  

**Trajectory Reference**:  
- **R07** confirmed the sequence, with `aggregate` producing `store_totals` after mapping and indexing.
