---
name: dependency-r06-r05
description: |
  Provisional Skill:
---

### Provisional Skill:  
**To deliver `mapped_rows` for reporting-line detail, first index accounts (`index_accounts`), then expand the store group (`expand_store`) to expose source rows, and finally map lines (`map_lines`).**  

#### Observations:  
- The trajectory **R05** successfully achieved `mapped_rows` by executing `index_accounts` → `expand_store` → `map_lines` → `publish` in 4 calls, meeting the required output with optimal efficiency.  
- **Evidence rules out** the need for `expand_account` or `expand_period` in this case, as their outputs (`account_expanded`, `period_expanded`) were already present in the initial worksheet.  
- **Untested possibilities** include alternative sequences (e.g., reordering expansions) or using `aggregate` if grouping totals were required, but these were unnecessary here.  

#### Applicability:  
This sequence applies when:  
1. `source_rows` are nested in a store group requiring expansion.  
2. `account_index` is needed to link postings to supplier records.  
3. The target output is `mapped_rows` (reporting-line assignment).  

#### Unresolved Cases:  
- Whether `expand_account` or `expand_period` is required if their outputs were missing initially (not tested here).  
- Whether `aggregate` could be used earlier if store-level totals were also needed (not applicable in this task).  

**Note:** This skill is provisional; alternative paths may exist depending on initial worksheet state.
