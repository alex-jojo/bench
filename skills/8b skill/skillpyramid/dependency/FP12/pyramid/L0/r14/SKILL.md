---
name: dependency-fp12-r14
description: |
  Skill: **Door Position Resolution Dependency**
---

### Skill: **Door Position Resolution Dependency**  
**Supported Rule**: To deliver the door-position table, the `resolve_door_positions` tool must be executed **before** publication. This step generates the required `door_positions` output, which is absent in the trajectory's available outputs.  

**Applicability**:  
- **Required for success**: The `resolve_door_positions` tool is mandatory to produce the deliverable (`door_positions`).  
- **Observation**: In trajectory R14, the publication failed because `door_positions` was never generated. The trajectory omitted this step, even though `wall_solids` and other wall-related outputs were created.  

**Unresolved Case**:  
- **Alternative Explanation**: Could other steps (e.g., `cut_openings`, `stitch_sheets`) indirectly infer door positions? The evidence rules this out, as `door_positions` is explicitly required and only produced by `resolve_door_positions`.  

**Citation**: Trajectory R14 (FP12) shows publication rejection due to missing `door_positions`, confirming the necessity of `resolve_door_positions`. This does not establish an "always" rule but highlights its critical role in this instance.
