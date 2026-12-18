---
name: dependency-r07-r11
description: |
  Provisional Skill: Account Expansion Dependency
---

### Provisional Skill: Account Expansion Dependency  
**Rule**: The `expand_account` tool requires the presence of `source_rows` to proceed successfully.  
**Applicability**: This rule applies when `expand_account` is attempted after loading the dictionary (`dictionary_attached`) and indexing accounts (`account_index`), but before generating `source_rows` via `map_lines`.  
**Observations**:  
- In trajectory **R11**, `expand_account` failed with a `candidate_void` status after `index_accounts` succeeded, indicating a missing prerequisite (likely `source_rows`).  
- The initial `starting_stock` included `base_worksheet`, but `source_rows` were not generated, as `map_lines` was not executed in this trajectory.  
- The failure rules out the possibility of completing `expand_account` without `source_rows` or other untested dependencies (e.g., period/store expansions).  

**Unresolved Cases**:  
- The exact prerequisite for `expand_account` (e.g., `source_rows`, `period_expanded`, or `store_expanded`) remains undetermined.  
- The interaction between `map_lines` and `expand_account` is untested, as this trajectory did not attempt to generate `source_rows`.  

**Alternative Explanations**:  
- The failure could stem from an unlisted dependency (e.g., a missing output from an unexecuted tool like `expand_period`).  
- The `expand_account` tool might require a specific order of operations (e.g., expanding period/store groups first), which was not tested here.  

**Citation**: Trajectory **R11** (step 4) demonstrates that `expand_account` fails when `source_rows` are absent, supporting the dependency rule while leaving other possibilities unresolved.
