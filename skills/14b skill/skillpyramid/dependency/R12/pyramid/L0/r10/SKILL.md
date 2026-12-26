---
name: dependency-r12-r10
description: |
  Provisional Skill: `map_lines` Dependency on `source_rows` via `expand_period`
---

### Provisional Skill: `map_lines` Dependency on `source_rows` via `expand_period`

**Supported Rule**:  
To produce `mapped_rows` (the required deliverable), **`map_lines` must be preceded by `expand_period`** to expose `source_rows`. This is established by the trajectory (R10):  
- `expand_period` (step 3) made `source_rows` available in `available_outputs`, enabling `map_lines` (step 4) to generate `mapped_rows`.  
- Without `expand_period`, `source_rows` would remain missing, making `map_lines` infeasible (as observed in other trajectories where this step failed).  

**Applicability**:  
- This rule applies when the deliverable requires `mapped_rows` and `source_rows` are not already present in `starting_stock`.  
- Prerequisites: Ensure `account_index` (from `starting_stock`) and `dictionary_attached` (via `load_dictionary`) are available before `map_lines`.  

**Unresolved Cases**:  
- **Untested Possibility**: Whether `expand_store` is strictly necessary for this deliverable. In R10, `expand_store` was executed but `store_expanded` was not used in the final output (`mapped_rows`). The evidence does not rule out its redundancy here.  
- **Evidence-Ruled-Out**: Using `map_lines` without first exposing `source_rows` via `expand_period` is invalid, as `source_rows` is a prerequisite for `map_lines`.  

**Trajectory Reference**:  
- R10 steps 3–4 demonstrate the dependency chain: `expand_period` → `source_rows` → `map_lines` → `mapped_rows`.  
- The terminal success confirms this sequence is sufficient for publication.  

**Alternative Explanations**:  
- If `source_rows` were already in `starting_stock`, `expand_period` could be skipped. However, this trajectory shows it was required here.
