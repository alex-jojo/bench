---
name: dependency-r07-r19
description: |
  Provisional Skill:
---

### Provisional Skill:  
**When the required deliverable is an account index (`account_index`), the `index_accounts` operation must be completed before publication.**  

#### Observations:  
- In trajectory **R19**, the `publish` action failed because the required output `account_index` was never generated.  
- The `index_accounts` tool, which produces `account_index`, was not called during the episode.  
- The `expand_store` operation was performed, but this only unlocked `source_rows` and `store_expanded`, which are unrelated to the required `account_index`.  

#### Applicability:  
- The evidence **rules out** the possibility of successful publication without first completing `index_accounts`.  
- The evidence **does not test** whether other prerequisites (e.g., `load_dictionary`) might also be required for `index_accounts` to succeed.  

#### Unresolved Cases:  
- It is unclear if `index_accounts` requires prior steps like `load_dictionary` or `map_lines` (not tested here).  
- A single example cannot confirm that `index_accounts` is **always** required for account index deliverables, but this case demonstrates its **necessity here**.  

#### Trajectory Reference:  
- **R19**: `publish` failed despite `expand_store` and `inspect` steps, as `account_index` was missing.
