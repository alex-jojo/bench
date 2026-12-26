---
name: dependency-r11-r08
description: |
  Provisional Skill: Period Expansion Enables Source Rows
---

### Provisional Skill: Period Expansion Enables Source Rows

**Supported Rule**:  
Expanding the period group (`expand_period`) after account and store expansions is necessary to generate the required `source_rows` output for the deliverable. This is evidenced by the trajectory where `source_rows` became available only after `expand_period` was executed (Step 3), enabling successful publication (Step 4).

**Applicability**:  
- **Prerequisite Expansions**: Account (`expand_account`) and store (`expand_store`) expansions must precede period expansion in this case, as their outputs were already available when `expand_period` was applied.  
- **Publication Dependency**: The deliverable requires `source_rows`, which is only produced by `expand_period` in this instance.  

**Unresolved Cases**:  
- It is untested whether `expand_period` alone could generate `source_rows` without prior account/store expansions. The evidence here does not rule out alternative dependencies (e.g., dictionary attachment or mapping steps).  
- Other trajectories might require different sequences or additional steps (e.g., `map_lines` or `index_accounts`) to unlock `source_rows`.  

**Cited Trajectory**:  
- **ID**: R08  
- **Observations**:  
  - `source_rows` appeared in `available_outputs` only after `expand_period` (Step 3).  
  - Publication succeeded immediately after this step, confirming `source_rows` met the deliverable.  

**Note**: This rule applies to this specific instance. A single example cannot establish universal dependencies; alternative explanations (e.g., implicit prerequisites) remain possible.
