---
name: dependency-r12-r10
description: |
  Provisional Skill: *Map Lines After Expanding Store/Period and Loading Dictionary*
---

### Provisional Skill: *Map Lines After Expanding Store/Period and Loading Dictionary*

**Supported Rules**  
1. **Expand Store and Period Groups**: To access `source_rows` (prerequisite for `map_lines`), expand both `store` and `period` groups. This was observed in trajectory R10 (steps 1 and 3), where `expand_store` and `expand_period` unlocked `source_rows` in the worksheet.  
2. **Load Dictionary Before Mapping**: Attaching the account dictionary (`load_dictionary`) is required before `map_lines` can assign reporting lines. Trajectory R10 (step 2) demonstrated this dependency, as `dictionary_attached` was available before `map_lines` was applied.  
3. **Direct Mapping to Deliverable**: Once `source_rows` and `dictionary_attached` are available, `map_lines` directly produces the required `mapped_rows` output (observed in R10, step 4).  

**Applicability**  
- This sequence applies when the target deliverable is `mapped_rows` and the worksheet lacks `source_rows` or `dictionary_attached`.  
- Reuse existing outputs (e.g., `account_expanded` from `starting_stock`) to avoid redundant steps.  

**Unresolved Cases**  
- **Order of Expansions**: Trajectory R10 expanded `store` before `period`, but the system allows reordering independent operations. It is untested whether expanding `period` first would also unlock `source_rows`.  
- **Alternative Prerequisites**: The evidence does not rule out other methods to unlock `source_rows` (e.g., via `expand_account` if the account group is exposed).  

**Trajectory Evidence**  
- R10: `expand_store` → `load_dictionary` → `expand_period` → `map_lines` → `publish` successfully delivered `mapped_rows` with 5 optimal calls.  

**Key Constraint**  
- Avoid applying `aggregate` or `index_accounts` unless `store_totals` or `account_index` are explicitly required, as they are not needed for this deliverable.
