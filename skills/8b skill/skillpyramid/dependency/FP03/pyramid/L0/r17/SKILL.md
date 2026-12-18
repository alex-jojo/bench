---
name: dependency-fp03-r17
description: |
  Skill: **Cut Openings Requires Wall Solids and Door Positions**
---

### Skill: **Cut Openings Requires Wall Solids and Door Positions**

**Supported Rules:**  
1. **Sequence Dependency:** To produce `walls_with_openings`, the intermediate output `wall_solids` must exist. This is confirmed by the trajectory, which extrudes walls to generate `wall_solids` (Step 7) before attempting publication. However, `walls_with_openings` was never created, indicating the missing step `cut_openings` (which requires `wall_solids` as input).  
2. **Prerequisite for Cutting:** The tool `cut_openings` depends on both `wall_solids` and `door_positions` (from `resolve_door_positions`). The trajectory omitted `resolve_door_positions`, leaving `door_positions` absent. This untested possibility (whether `door_positions` is mandatory) remains unresolved, as the failure could stem from either missing `cut_openings` or unmet prerequisites for it.  

**Observations:**  
- The trajectory successfully generated `wall_solids` (Step 7) but skipped `cut_openings`, leading to the rejection of the final publication.  
- `resolve_door_positions` was not executed, so `door_positions` was absent. This rules out the possibility that `door_positions` were already available in the starting stock or inferred from earlier steps.  

**Unresolved Cases:**  
- The failure could be due to the absence of `cut_openings` (confirmed) or the absence of `door_positions` (untested). The evidence does not distinguish between these two possibilities.  
- A single example (this trajectory) cannot establish an "always" or "never" rule for dependencies between `resolve_door_positions` and `cut_openings`.  

**Applicability:**  
This skill applies when the target output is `walls_with_openings`, requiring `wall_solids` and potentially `door_positions`. It highlights the necessity of `cut_openings` but leaves open whether `resolve_door_positions` is a mandatory prior step.
