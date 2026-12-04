---
name: dependency-r05-r09
description: |
  Provisional Skill: Account Index Generation Workflow
---

### Provisional Skill: Account Index Generation Workflow

**Established Rule**:  
When the required output is `account_index`, and `source_rows` are not already available in the worksheet, **expand_store** must be executed first to generate `source_rows`, followed by **index_accounts** to produce the `account_index`. This sequence was validated in trajectory R09, where `source_rows` were absent from the initial `starting_stock`, necessitating `expand_store` before `index_accounts` could succeed.

**Observations**:  
- Trajectory R09 confirmed that `index_accounts` requires `source_rows` as a prerequisite (not present in `starting_stock`).  
- The `expand_store` operation unlocked `source_rows`, enabling `index_accounts` to complete successfully.  
- Publication succeeded after fulfilling the `account_index` requirement, demonstrating the correctness of this sequence.

**Untested Possibilities**:  
- Alternative methods to obtain `source_rows` (e.g., via `expand_account` or `expand_period`) were not explored in this case.  
- Whether `index_accounts` could bypass `source_rows` if derived from other outputs (e.g., `mapped_rows` or `store_expanded`) remains untested.  

**Limitations**:  
- A single trajectory cannot confirm this as an *always* applicable rule. Other workflows might require different prerequisites or tool sequences.  
- The necessity of `inspect` to identify missing prerequisites (e.g., `source_rows`) was not explicitly tested here.  

**Applicability**:  
This rule applies to tasks where `account_index` is the target output and `source_rows` are not preloaded. Future tasks should first check for `source_rows` availability (via `inspect`) and use `expand_store` if needed.
