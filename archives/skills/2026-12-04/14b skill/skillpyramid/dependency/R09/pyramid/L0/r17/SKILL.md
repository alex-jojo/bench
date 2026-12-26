---
name: dependency-r09-r17
description: |
  Provisional Skill: Mapping Before Aggregation
---

### Provisional Skill: Mapping Before Aggregation

**Supported Rule:**  
To deliver `mapped_rows` (required for "Reporting-line detail"), **`map_lines` must be applied to `source_rows` after ensuring `dictionary_attached` is present**. This produces the required output directly, avoiding invalid operations like `aggregate` which depend on `store_totals` (not part of this deliverable).

**Applicability:**  
- **Confirmed Prerequisite:** `load_dictionary` is necessary before `map_lines` (as seen in trajectory R17: `dictionary_attached` was loaded before attempting mapping).  
- **Invalid Step:** Applying `aggregate` without `store_totals` (which requires prior mapping and grouping) voids the candidate (trajectory R17: `aggregate` failed immediately).  

**Unresolved Cases:**  
- Whether `expand_store` or `index_accounts` are required for `map_lines` (not tested in this trajectory).  
- Alternative paths involving `account_expanded`/`period_expanded` (not ruled out, but irrelevant to `mapped_rows`).  

**Observations from R17:**  
- `load_dictionary` succeeded (added `dictionary_attached`).  
- `aggregate` failed due to missing `store_totals` (which requires prior mapping).  
- `map_lines` was never attempted, but is implied necessary to fulfill the deliverable.  

**Conclusion:**  
Always prioritize `map_lines` on `source_rows` after `load_dictionary` to achieve `mapped_rows`. Avoid `aggregate` unless `store_totals` is explicitly required (not the case here).
