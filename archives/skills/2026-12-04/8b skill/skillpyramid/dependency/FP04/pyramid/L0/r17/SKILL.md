---
name: dependency-fp04-r17
description: |
  Provisional Skill: **Cutting Openings Requires Extruded Walls**
---

### Provisional Skill: **Cutting Openings Requires Extruded Walls**

**Supported Rules:**  
1. **Extrude Walls First:** The `extrude_walls` tool must complete successfully before `cut_openings` can be applied. This is evidenced by the trajectory's step 5 producing `wall_solids`, which is a prerequisite for scheduling openings.  
2. **Missing Critical Step:** The trajectory failed to invoke `cut_openings`, resulting in the absence of `walls_with_openings` in the final inventory. This directly caused the publication rejection.  

**Applicability:**  
- **Required for Success:** To achieve the target output `walls_with_openings`, `cut_openings` must be executed after `extrude_walls`.  
- **Order Dependency:** Tools like `trace_rooms` or `build_floor_slabs` (steps 6 and 7) can be reordered independently but do not replace the necessity of `cut_openings`.  

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` or `stitch_sheets` indirectly enable `cut_openings`? The evidence rules this out, as `cut_openings` requires explicit scheduling of openings, not just calibration or room tracing.  
- **Tool Availability:** The `cut_openings` tool was not used in the trajectory, but its absence is not a system limitation—it is a procedural oversight.  

**Citation:**  
- Trajectory `R17` confirms `wall_solids` (step 5) exists but lacks `walls_with_openings` (required output). The `cut_openings` tool is unused, and publication failed due to missing artifacts.  

**Conclusion:**  
The trajectory demonstrates that `cut_openings` is a mandatory step after `extrude_walls`. This rule applies to all instances requiring scheduled openings but does not preclude alternative workflows if `cut_openings` is bypassed (e.g., via manual adjustments).
