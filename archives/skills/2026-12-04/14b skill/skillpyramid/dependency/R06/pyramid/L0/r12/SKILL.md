---
name: dependency-r06-r12
description: |
  Provisional Skill: Prerequisite for Indexing Accounts
---

### Provisional Skill: Prerequisite for Indexing Accounts

**Observations from Trajectory R12**  
- Attempting `index_accounts` without first attaching the account dictionary via `load_dictionary` caused the work order to fail (candidate voided).  
- The required output `account_index` was never produced, despite `account_expanded` and `source_rows` being available.  

**Established Rule**  
- **`index_accounts` requires `dictionary_attached` as a prerequisite.**  
  - The failure in step 4 confirms that the operation cannot proceed without the dictionary being loaded.  

**Untested Possibility**  
- Whether `index_accounts` also requires `account_expanded` or `source_rows` as prerequisites (not ruled out by this trajectory).  

**Alternative Explanations**  
- The failure might stem from missing `source_rows` or incomplete expansion of account groups, but the trajectory shows `source_rows` were available after `expand_store`.  

**Applicability**  
- Always perform `load_dictionary` before `index_accounts` to avoid voiding the candidate.  
- This rule is specific to this instance; other trajectories may have different dependencies.  

**Unresolved Cases**  
- Whether other operations (e.g., `map_lines`, `aggregate`) depend on `dictionary_attached` remains untested.
