---
name: dependency-fp07-r16
description: |
  Provisional Skill: **Sequential Processing for Complete Model Assembly**
---

### Provisional Skill: **Sequential Processing for Complete Model Assembly**  
**Supported Rules:**  
1. **Room Boundaries Must Precede Floor Slabs:** `trace_rooms` (produces `room_boundaries`) is required before `build_floor_slabs` (produces `floor_slabs`), as `room_boundaries` are a prerequisite for defining floor slab geometry.  
2. **Door Positions Enable Openings:** `resolve_door_positions` (produces `door_positions`) must precede `cut_openings` (produces `walls_with_openings`), as door positions determine where openings are cut in wall solids.  
3. **Integrated Calibration and Assembly:** `stitch_sheets` (produces `assembled_plan`) and calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) are implicitly required to align fragments, as `assembled_plan` is in the starting stock.  

**Applicability:**  
This sequence applies when the starting inventory includes `assembled_plan`, `wall_axes`, `split_axes`, and wall solids, and the target requires finalizing door openings and floors.  

**Unresolved Cases:**  
- **Alternative Order for Wall Processing:** Could `extrude_walls` (produces `wall_solids`) precede `trace_rooms`? The evidence does not rule this out, as `wall_solids` is in the starting stock.  
- **Dependency on Calibration:** While `assembled_plan` is present, the role of `calibrate_mosaic` (produces `metric_mosaic`) remains untested in this trajectory.  

**Citations:**  
- Trajectory `R16` confirms `trace_rooms → build_floor_slabs → resolve_door_positions → cut_openings → publish` as a valid path.  
- Observations in steps 1–5 validate the necessity of intermediate outputs for subsequent tools.  

**Note:** This skill is instance-specific; other workflows may exist depending on starting stock or tool availability.
