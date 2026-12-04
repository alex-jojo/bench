---
name: dependency-r07-r06
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Assign reporting lines to source accounts using `map_lines` after loading the account dictionary and indexing accounts.**

#### Observations:  
- The trajectory successfully achieved the target deliverable (`mapped_rows`) by applying `map_lines` after prerequisite steps:  
  1. `load_dictionary` (attached the account dictionary).  
  2. `index_accounts` (linked source accounts to supplier keys).  
  3. `map_lines` (assigned reporting lines to postings).  
- Publication succeeded only after `mapped_rows` was available, confirming this output satisfies the work order.  

#### Applicability:  
- This sequence is required when the deliverable explicitly demands **reporting-line detail** on source accounts.  
- Prerequisites (`load_dictionary`, `index_accounts`) ensure data alignment for `map_lines` to function correctly.  

#### Unresolved Cases:  
- **Untested possibility**: Could `map_lines` bypass `index_accounts` if the supplier batch already contains indexed accounts?  
- **Evidence rules out**: Aggregation (`aggregate`) or expansion tools (`expand_*`) are unnecessary here, as the deliverable does not require grouped totals or nested data access.  

#### Trajectory Reference:  
- **ID**: R06  
- **Key steps**: `load_dictionary` → `index_accounts` → `map_lines` → `publish` (all successful).  
- **No alternative explanations** are supported by this trajectory.  

This skill assumes the supplier batch lacks pre-indexed accounts and the dictionary must be attached first. Further testing would validate if these prerequisites are universally required.
