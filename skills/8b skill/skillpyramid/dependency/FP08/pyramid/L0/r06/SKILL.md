---
name: dependency-fp08-r06
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Supported Rules**:  
1. **Calibration and Assembly First**: Assemble the plan (`stitch_sheets`) and calibrate fragments (`calibrate_mosaic`) to establish a unified metric framework. This ensures alignment for subsequent operations.  
2. **Axis Processing**: Extract and split wall axes (`extract_wall_axes`, `split_intersections`) to define structural relationships, then weld endpoints (`weld_endpoints`) to form a coherent wall network.  
3. **Extrusion Before Openings**: Generate full-height wall solids (`extrude_walls`) before cutting openings (`cut_openings`). This sequence ensures openings are correctly positioned within solid walls.  
4. **Avoid Unnecessary Steps**: Tracing rooms (`trace_rooms`) is not required for delivering walls with openings. Its failure in trajectory R06 rules out its necessity for this task.  

**Applicability**:  
- **Calibration and Assembly**: Mandatory for aligning fragments (e.g., `stitch_sheets`, `calibrate_mosaic`).  
- **Axis Processing**: Required to define wall geometry before extrusion.  
- **Extrusion and Openings**: Directly tied to the target output (`walls_with_openings`).  
- **Trace Rooms**: Untested in this context; evidence (failure in R06) suggests it is irrelevant here.  

**Unresolved Cases**:  
- **Trace Rooms**: May be valid for other tasks (e.g., room boundary identification), but not required for this specific deliverable.  
- **Alternative Path**: Could `cut_openings` be applied to pre-extruded walls? The trajectory’s failure suggests this step was omitted, but the tool’s existence implies it is a valid alternative if wall solids are available.  

**Citations**:  
- Trajectory R06: The failure of `trace_rooms` (step 6) confirms it is not needed for this task.  
- Observations: The missing `extrude_walls` and `cut_openings` steps indicate the correct workflow requires these operations to achieve the target output.  

**Note**: This skill applies to instances requiring walls with openings but does not generalize to tasks involving room boundaries or other deliverables.
