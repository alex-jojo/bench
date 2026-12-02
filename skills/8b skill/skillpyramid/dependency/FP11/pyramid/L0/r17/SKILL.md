---
name: dependency-fp11-r17
description: |
  Skill: **Wall Openings Require Explicit Cutting**
---

### Skill: **Wall Openings Require Explicit Cutting**
**Supported Rule:** To deliver "walls_with_openings," the tool `cut_openings` must be applied after constructing wall solids and resolving door positions.  
**Applicability:** This rule applies when the target output is "walls_with_openings" and the inventory lacks this artifact.  
**Observations:**  
- Trajectory R17 failed to produce `walls_with_openings`, despite completing steps like `weld_endpoints` and `trace_rooms`.  
- The final inventory included `floor_slabs`, `room_boundaries`, and `assembled_plan` but no `walls_with_openings`, confirming the missing step.  
- The tool `cut_openings` (which produces `walls_with_openings`) was not executed in the trajectory.  

**Unresolved Case:**  
- The absence of `door_positions` in the inventory (required for `cut_openings`) suggests a potential dependency gap. However, the evidence does not confirm whether `resolve_door_positions` was skipped or if `cut_openings` could operate without it.  
- **Alternative Explanation:** If `resolve_door_positions` was omitted, `cut_openings` might still proceed using default parameters, but this is untested.  

**Actionable Insight:**  
Ensure `cut_openings` is included in the workflow after `extrude_walls` and `resolve_door_positions` to guarantee the required output.
