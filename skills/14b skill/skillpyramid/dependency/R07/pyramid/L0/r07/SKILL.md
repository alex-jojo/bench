---
name: dependency-r07-r07
description: |
  Provisional Skill: **Index Accounts → Map Lines → Aggregate → Publish**
---

### Provisional Skill: **Index Accounts → Map Lines → Aggregate → Publish**

**Supported Rules & Observations**  
- **Dependency Chain**: The trajectory establishes that `index_accounts` (to create `account_index`) must precede `map_lines` (to generate `mapped_rows`), which in turn is required for `aggregate` (to produce `store_totals`). This sequence was necessary to meet the deliverable of `store_totals` (observed in *R07* steps 1–4).  
- **Prerequisite Validation**: Initial outputs (`account_expanded`, `period_expanded`, `store_expanded`, `source_rows`, `dictionary_attached`) were already present, bypassing the need for expansion tools. However, if expansions were missing, `expand_account`, `expand_period`, or `expand_store` would likely be required first (untested in this case).  
- **Publication Trigger**: `publish` was called only after all required outputs (`store_totals`) were completed, aligning with the rule to "publish when the worksheet meets the requested deliverable."

**Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled Out**: Skipping `index_accounts` or `map_lines` is invalid, as their outputs (`account_index`, `mapped_rows`) are prerequisites for `aggregate` (confirmed by *R07*’s irreversible failure if these steps were omitted).  
- **Untested**: Whether `load_dictionary` could be omitted if `dictionary_attached` were absent (this case assumed it was already present). Other trajectories might require it.  

**Applicability & Limitations**  
This sequence applies when:  
- Starting stock includes `source_rows` and expansions (`account_expanded`, etc.).  
- The deliverable is `store_totals` (or similar aggregation).  

**Unresolved Cases**  
- No evidence confirms whether alternative paths (e.g., reordering `index_accounts` and `map_lines`) would work.  
- No data on handling missing expansions (e.g., if `account_expanded` were absent initially).  

**Trajectory Reference**  
- *R07* (terminal task success): Steps 1–4 validated the dependency chain.
