---
name: dependency-fp03-r19
description: |
  Provisional Skill: **Wall Network Completion and Floor Slab Integration**
---

### Provisional Skill: **Wall Network Completion and Floor Slab Integration**

**Supported Rules:**  
1. **Sequential Dependency:** After assembling the plan (`assembled_plan`) and creating the wall network (`wall_network`), **`build_floor_slabs`** must be executed to generate `floor_slabs` before final publication.  
2. **Door Opening Integration:** The `cut_openings` tool (producing `walls_with_openings`) and `resolve_door_positions` (producing `door_positions`) are required to satisfy the target deliverable of "walls with all scheduled door openings."  
3. **Room Boundaries:** The `trace_rooms` tool (producing `room_boundaries`) is necessary to fully define the complete model, as it identifies enclosed rooms.  

**Applicability:**  
This sequence applies to work orders requiring a complete model with floors, walls, and door openings. The trajectory **R19** failed because these steps were omitted, leaving critical outputs missing.  

**Unresolved Cases:**  
- **Alternative Explanation:** If the target deliverable explicitly excludes door openings (e.g., a "walls-only" model), `cut_openings` and `resolve_door_positions` might be unnecessary. However, the task explicitly mandates "walls with all scheduled door openings," ruling this out in this instance.  
- **Untested Possibility:** The `calibrate_mosaic` tool (producing `metric_mosaic`) could theoretically replace `calibrate_east_sheet` and `calibrate_west_sheet`, but the trajectory’s success depends on the existing calibration steps.  

**Observations:**  
- **Confirmed:** The trajectory’s failure (publication rejection) directly correlates with missing outputs (`floor_slabs`, `walls_with_openings`, `door_positions`, `room_boundaries`).  
- **Ruled Out:** The absence of `build_floor_slabs` and related tools invalidates the complete model, confirming their necessity for the target deliverable.  

**Citation:** Trajectory `R19` (FP03) demonstrates that omitting these steps leads to rejection, establishing their critical role in the workflow.
