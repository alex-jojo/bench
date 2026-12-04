---
name: dependency-r05-r06
description: |
  Provisional Skill:
---

### Provisional Skill:  
**To deliver `mapped_rows` for reporting-line detail, perform `index_accounts`, `load_dictionary`, and `map_lines` in sequence, then publish.**  

#### Observations from Trajectory R06:  
- The required output `mapped_rows` was achieved via `map_lines` after prerequisites `account_index` (from `index_accounts`) and `dictionary_attached` (from `load_dictionary`) were completed.  
- Publishing succeeded immediately after `map_lines`, confirming the deliverable was met.  
- Work units and calls were minimized (4 total calls), aligning with the "fewest calls" objective.  

#### Untested Possibilities vs. Ruled-Out Cases:  
- **Untested**: Alternative sequences (e.g., reordering `load_dictionary` and `index_accounts`) or skipping expansions (e.g., `expand_account`, `expand_period`) if they are not prerequisites.  
- **Ruled Out**: Applying `aggregate` or `expand_store` prematurely (not needed for `mapped_rows`).  

#### Applicability and Limitations:  
- This rule applies when the deliverable explicitly requires `mapped_rows` and the worksheet lacks `account_index` or `dictionary_attached`.  
- A single trajectory cannot confirm universality; other cases might require different steps (e.g., if `dictionary_attached` is already present).  

#### Unresolved Cases:  
- Whether `index_accounts` and `load_dictionary` are strictly required if the supplier’s batch already includes indexed accounts or a preloaded dictionary.
