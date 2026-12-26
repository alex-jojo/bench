---
name: dependency-fp10-r14
description: |
  Provisional Skill: Floor-Plan Model Assembly
---

### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Trace Rooms First**: `trace_rooms` must precede floor and wall construction to define room boundaries (`room_boundaries`), which are required for `build_floor_slabs` and `build_wall_footprints`.  
2. **Sequential Wall Processing**:  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` (using `door_positions` from starting stock) to produce `walls_with_openings`.  
3. **Reuse Starting Stock**: Pre-existing `assembled_plan`, `metric_mosaic`, and `door_positions` are sufficient for door placement and calibration, avoiding redundant steps like `stitch_sheets` or recalibrating fragments.  
4. **Publish When Complete**: Submission requires all deliverables (`floor_slabs`, `walls_with_openings`, and confirmed `room_boundaries`) in inventory.  

**Applicability**  
- This sequence applies when starting stock includes `assembled_plan`, `door_positions`, and wall/network data (`wall_network`, `split_axes`).  
- Assumes no need for recalibration (`calibrate_east_sheet`, `calibrate_west_sheet`) or mosaic adjustment (`calibrate_mosaic`) due to pre-validated inputs.  

**Unresolved Cases**  
- **Untested Possibility**: Could `extrude_walls` be skipped if `wall_footprints` suffice for the deliverable?  
- **Evidence-Ruled Out**: No need for `stitch_sheets` or fragment calibration here, as `assembled_plan` is already provided.  

**Trajectory Reference**  
- **R14**: Confirmed `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `cut_openings` → `publish` workflow succeeds with starting stock.  

**Alternative Explanations**  
- If `door_positions` were missing, `resolve_door_positions` would be required before `cut_openings`.  
- Other instances might require `split_intersections` or `weld_endpoints` if wall axes/networks are incomplete.
