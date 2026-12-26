---
name: dependency-r06-r08
description: |
  Provisional Skill: Expand Store Group to Generate Source Rows
---

### Provisional Skill: Expand Store Group to Generate Source Rows

**Supported Rule**:  
Expanding the store group (`expand_store`) is necessary to produce the required `source_rows` output for the deliverable. This was observed in trajectory **R08**, where `source_rows` appeared in `available_outputs` after `expand_store` was executed (step 3). Publishing succeeded immediately afterward (step 4), confirming that `source_rows` met the work order’s target.

**Applicability**:  
- **Required for Deliverable**: The trajectory establishes that `expand_store` is a critical prerequisite for generating `source_rows`, which is explicitly named as the deliverable.  
- **Order of Operations**: Expanding `account` and `period` groups (steps 1–2) did not produce `source_rows`, but they may be part of a broader worksheet setup. However, the evidence does not confirm their necessity for the deliverable itself.  

**Untested Possibilities**:  
- Whether `expand_account` or `expand_period` could be omitted if the worksheet structure allows skipping them (e.g., if `source_rows` are already accessible without full group expansion).  
- Alternative paths to `source_rows` (e.g., via `map_lines` or `aggregate`) are not ruled out, though they were not tested in this trajectory.  

**Unresolved Cases**:  
- The role of `account_index` and `dictionary_attached` in enabling `source_rows` remains unexplored. Their presence in `starting_stock` suggests they may be prerequisites for expansions but were not directly tested here.  

**Caveat**:  
A single trajectory cannot establish universal rules. For example, `source_rows` might depend on other factors (e.g., `map_lines` or `index_accounts`) in different configurations. Always verify prerequisites and worksheet state before applying expansions.
