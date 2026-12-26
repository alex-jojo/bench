---
name: dependency-fp05-r17
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Required Sequence for Walls with Openings**  
To generate `walls_with_openings`, the process necessitates first resolving door positions via `resolve_door_positions` and then cutting openings using `cut_openings` on wall solids. This sequence is inferred from the trajectory's failure to include these steps before publication, which led to a rejected deliverable.  

### Observations:  
- **Confirmed Applicability**: The trajectory successfully produced `wall_solids` (via `extrude_walls`) but omitted `resolve_door_positions` and `cut_openings`, directly preventing the final output.  
- **Evidence Rules Out**: The absence of `walls_with_openings` in the final inventory confirms that `cut_openings` was not executed, invalidating the possibility of bypassing door resolution.  
- **Unresolved Case**: The trajectory’s failure to include `resolve_door_positions` suggests a possible dependency gap, but alternative explanations (e.g., missing inputs) are not ruled out without further evidence.  

### Citation:  
Trajectory `R17` (FP05) demonstrates that `walls_with_openings` cannot be achieved without explicitly resolving door positions and cutting openings, as the publication rejection confirms the missing artifact.
