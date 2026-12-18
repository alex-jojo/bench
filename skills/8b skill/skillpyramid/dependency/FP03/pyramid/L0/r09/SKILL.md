---
name: dependency-fp03-r09
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Extrude Walls → Trace Rooms → Build Floor Slabs → Resolve Door Positions → Cut Openings → Publish**  
   - The trajectory demonstrates that these steps are required in this order to produce the final deliverable (`complete_model`).  
   - **Observations**:  
     - `extrude_walls` (step 1) generates `wall_solids`, a prerequisite for `cut_openings` (step 5).  
     - `trace_rooms` (step 2) produces `room_boundaries`, a necessary output for defining enclosed spaces.  
     - `resolve_door_positions` (step 4) and `cut_openings` (step 5) are interdependent: door positions guide openings in wall solids.  
     - `build_floor_slabs` (step 3) is executed after wall and room structures are defined.  
     - `publish` (step 6) is the terminal action, validated by the presence of all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`).  

2. **Avoid Unnecessary Calibration Steps**  
   - **Ruled Out**: The trajectory does not use `calibrate_east_sheet`, `calibrate_west_sheet`, or `calibrate_mosaic`, despite the starting stock including `east_metric`, `west_metric`, and `source_sheets`.  
   - **Untested Possibility**: Calibration might be optional in this instance, but its absence does not invalidate the workflow. Alternative explanations (e.g., pre-calibrated inputs) are preserved.  

**Unresolved Cases**:  
- **Alternative Path**: Could `stitch_sheets` or `split_intersections` be required in other scenarios? The trajectory’s success without these tools does not rule out their necessity in different contexts.  
- **Order Flexibility**: Could `trace_rooms` or `build_floor_slabs` be reordered? The trajectory’s sequence suggests dependencies (e.g., walls must exist before floor slabs), but this requires further validation.  

**Applicability**: This skill applies to instances where the target deliverable includes walls with openings, room boundaries, and floor slabs, and where starting stock includes `assembled_plan`, `wall_network`, and `split_axes`.
