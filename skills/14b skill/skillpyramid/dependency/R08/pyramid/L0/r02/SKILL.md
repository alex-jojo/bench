---
name: dependency-r08-r02
description: |
  Provisional Skill: Expand Account Group for Materialized Source Accounts
---

### Provisional Skill: Expand Account Group for Materialized Source Accounts

**Supported Rule**:  
To fulfill a work order requiring `account_expanded` (materialized source account codes), **apply `expand_account`** after ensuring `account_index` is available. This was confirmed in trajectory **R02**, where `expand_account` produced the required output, enabling successful publication.

**Applicability**:  
- **Required when**: The deliverable explicitly needs `account_expanded` (e.g., "hand off worksheet with original source account codes materialized").  
- **Prerequisite**: `account_index` must already exist (as in starting_stock).  
- **Independence**: Other expansions (e.g., `expand_period`) are **not required** for this target, though they may be performed if present in the worksheet.  

**Unresolved Cases**:  
- **Untested possibility**: Could `expand_account` be skipped if `account_expanded` is already present in starting_stock? (Not tested here.)  
- **Alternative explanation**: The `expand_period` step in R02 may have been redundant for this task but did not interfere with success.  

**Evidence**:  
- Trajectory **R02** shows `expand_account` directly enabled publication after producing `account_expanded`.  
- The evidence **rules out** the need for `map_lines` or `aggregate` in this case, as they were not used.  

**Preserve Alternatives**:  
Other expansions (e.g., `expand_store`) may be valid in different contexts but are not required here.
