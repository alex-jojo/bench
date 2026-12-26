---
name: dependency-r05-r16
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Mapping Lines Requires Explicit Period Expansion**  
The observations establish that applying `map_lines` after `index_accounts` and `expand_store` leads to a candidate void, even though `period_expanded` is present in the available outputs. This suggests that the `map_lines` tool depends on the `expand_period` operation being explicitly called, not just the presence of `period_expanded` in the worksheet.  

**Tested Possibility (Ruled Out):**  
The system cannot apply `map_lines` without first calling `expand_period`, even if `period_expanded` is already available. The trajectory’s failure to perform `expand_period` (despite `period_expanded` being in starting_stock) caused the candidate to void.  

**Untested Possibility (Unresolved):**  
Could `map_lines` function correctly if `expand_period` is not called, relying instead on `period_expanded` being preloaded? The evidence does not resolve this, as the trajectory’s failure may stem from a dependency on `expand_period` being explicitly performed, not just the presence of `period_expanded`.  

**Key Rule:**  
`map_lines` requires `expand_period` to be called explicitly, not just the presence of `period_expanded` in the worksheet.  

**Trajectory ID:** R16  
**Observation:** Step 4 (`map_lines`) failed with `candidate_void`, while `period_expanded` was present in available outputs.
