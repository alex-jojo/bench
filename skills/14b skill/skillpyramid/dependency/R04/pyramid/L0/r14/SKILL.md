---
name: dependency-r04-r14
description: |
  Provisional Skill: Index Accounts After Expanding Account Group
---

### Provisional Skill: Index Accounts After Expanding Account Group

**Supported Rule**:  
The evidence establishes that applying `index_accounts` without first expanding the account group (`expand_account`) results in an irreversible failure (candidate void). This is confirmed by the trajectory where `index_accounts` was called at step 4, leading to `candidate_voided: true` and termination of the order.

**Applicability**:  
- **Required Prerequisite**: `expand_account` must be executed before `index_accounts`.  
- **Observation**: In trajectory R14, `index_accounts` failed because `account_expanded` was not in `available_outputs` (it was missing initially and never produced).  

**Untested Possibilities**:  
- Whether `expand_account` followed by `index_accounts` would succeed (not tested in this trajectory).  
- Whether other steps (e.g., `map_lines` or `load_dictionary`) are required for the deliverable `source_rows` (not addressed here).  

**Alternative Explanations**:  
- The failure might also stem from missing prerequisites for `index_accounts` beyond `account_expanded` (e.g., incomplete data mapping or dictionary attachment).  
- The `source_rows` deliverable might require `map_lines` to assign reporting lines, but this was not attempted in the trajectory.  

**Cited Evidence**:  
- Trajectory R14: `index_accounts` caused `candidate_voided: true` when `account_expanded` was not available.  
- Initial `available_outputs` included `account_index` but not `account_expanded`, indicating the expansion step was unperformed.  

**Actionable Guidance**:  
Always perform `expand_account` before `index_accounts` to avoid voiding the candidate. Prioritize expansions (`expand_store`, `expand_period`, `expand_account`) to unlock prerequisites for indexing and mapping.
