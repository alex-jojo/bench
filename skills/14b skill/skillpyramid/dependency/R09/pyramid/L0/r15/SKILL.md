---
name: dependency-r09-r15
description: |
  Provisional Skill: Account Expansion Required Before Mapping
---

### Provisional Skill: Account Expansion Required Before Mapping

**Supported Rule**:  
To perform `map_lines`, the prerequisite `source_rows` must be available. This requires prior execution of `expand_account` to generate `account_expanded`, which provides the necessary source data.  

**Applicability**:  
- Observed failure in trajectory **R15** when `map_lines` was called without `source_rows` (missing from `available_outputs`).  
- `expand_account` was not executed in the trajectory, leaving `account_expanded` and `source_rows` ungenerated.  

**Evidence Rules Out**:  
- Direct use of `map_lines` without first expanding the account group via `expand_account`.  

**Untested Possibility**:  
- Whether `expand_period` or `expand_store` could indirectly provide `source_rows` (unconfirmed; no evidence supports this).  

**Unresolved Cases**:  
- Whether `source_rows` could be derived from `base_worksheet` or other starting_stock items (not explicitly ruled out).  

**Trajectory Reference**:  
- **R15**: `map_lines` triggered irreversible failure due to missing `source_rows`, confirming dependency on `expand_account`.
