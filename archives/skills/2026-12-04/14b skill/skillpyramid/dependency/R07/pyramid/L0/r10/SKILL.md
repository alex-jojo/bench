---
name: dependency-r07-r10
description: |
  Provisional Skill: Reporting-line Assignment Workflow
---

### Provisional Skill: Reporting-line Assignment Workflow

**Supported Rule:**  
To deliver original postings with reporting lines assigned to source accounts (`mapped_rows`), perform the sequence:  
1. `expand_account` (to access account group data)  
2. `index_accounts` (to link source accounts to supplier records)  
3. `expand_store` (to expose store group data)  
4. `map_lines` (to assign reporting lines to postings)  
5. `publish` (once `mapped_rows` is available).  

**Applicability:**  
This sequence applies when:  
- The starting_stock includes `period_expanded` and `dictionary_attached` (as in trajectory R10).  
- The deliverable requires `mapped_rows` as the final output.  
- No prior processing steps (e.g., `aggregate` or `expand_period`) are required for the target.  

**Observations from R10:**  
- `expand_account` and `index_accounts` enabled account data linkage.  
- `expand_store` revealed `source_rows`, a prerequisite for `map_lines`.  
- `map_lines` directly produced the required `mapped_rows`, enabling publication.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Alternative sequences (e.g., reordering `expand_store` and `index_accounts`) or using `load_dictionary` instead of relying on starting_stock.  
- **Ruled Out:** Use of `aggregate` or `expand_period` in this case, as they were irrelevant to the deliverable (`store_totals` and period groups were not required).  

**Reservations:**  
This rule is provisional and context-dependent. Other trajectories may require different steps (e.g., if `source_rows` were missing or `dictionary_attached` was not preloaded).
