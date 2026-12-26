---
name: dependency-r03-r17
description: |
  Provisional Skill: Index Accounts Before Mapping
---

### Provisional Skill: Index Accounts Before Mapping

**Supported Rule**:  
To deliver `mapped_rows` (reporting-line assignments), first perform `index_accounts` to establish the account index linking source accounts to supplier records. This is a prerequisite for mapping operations.  

**Applicability**:  
- Observed in trajectory **R17**: `index_accounts` was successfully executed (step 2), producing `account_index` and enabling further processing.  
- The failed attempt to run `aggregate` (step 4) likely failed due to missing prerequisites (e.g., `mapped_rows` or `store_totals` were not yet available).  

**Untested Possibility**:  
Whether `map_lines` (to generate `mapped_rows`) is required after `index_accounts` remains untested in this trajectory. The evidence does not confirm if `map_lines` is necessary or if `publish` could be used directly after `index_accounts`.  

**Evidence-Ruled-Out Case**:  
Using `aggregate` before `mapped_rows` is invalid. The trajectory shows that attempting `aggregate` without the required grouping data (e.g., `mapped_rows` or `store_expanded`) caused a permanent void, ending the order.  

**Unresolved Case**:  
Whether `map_lines` is the minimal required step after `index_accounts` to fulfill the deliverable is unresolved. Alternative paths (e.g., publishing directly after `index_accounts`) are not confirmed by this data.  

**Cited Trajectory**:  
- R17: `index_accounts` succeeded (step 2), but `aggregate` failed (step 4).
