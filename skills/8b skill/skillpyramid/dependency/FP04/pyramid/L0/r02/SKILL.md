---
name: dependency-fp04-r02
description: |
  Skill: Wall Openings Require Explicit Cutting
---

### Skill: Wall Openings Require Explicit Cutting  
**Supported Rule**: To produce `walls_with_openings`, the `cut_openings` tool must be applied after resolving door positions (`door_positions`).  
**Applicability**: This rule applies when the target deliverable is `walls_with_openings` and `door_positions` is available.  
**Observations**:  
- Trajectory R02 resolved door positions (step 7) but skipped `cut_openings`, resulting in a publication rejection.  
- The inventory never included `walls_with_openings`, confirming the necessity of this step.  
**Unresolved Case**: If `door_positions` is missing, `cut_openings` cannot proceed. However, this scenario is not tested here.  
**Alternative Explanation**: The rejection might stem from missing outputs unrelated to openings (e.g., floor slabs or room boundaries), but the absence of `walls_with_openings` directly rules out this possibility.  

**Citation**: Trajectory R02 (steps 1–8) demonstrates that `cut_openings` was omitted, leading to a failed publication.
