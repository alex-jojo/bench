---
name: dependency-fp09-r14
description: |
  Provisional Skill for Wall Model Delivery (Trajectory R14)
---

### Provisional Skill for Wall Model Delivery (Trajectory R14)

**Supported Rules & Dependencies**  
1. **Preprocessing for Wall Network**:  
   - `split_intersections` (producing `split_axes`) must precede `weld_endpoints` (producing `wall_network`).  
   - Observed in steps 1→2, enabling wall endpoint joining.  

2. **Door Positioning Dependency**:  
   - `resolve_door_positions` (producing `door_positions`) is required before `cut_openings`.  
   - Confirmed in steps 3→7, as door coordinates are needed to cut openings in wall solids.  

3. **Room Boundaries for Footprints**:  
   - `trace_rooms` (producing `room_boundaries`) enables `build_wall_footprints`.  
   - Observed in steps 4→5, ensuring footprints align with enclosed spaces.  

4. **Extrusion Before Cutting**:  
   - `extrude_walls` (producing `wall_solids`) must occur before `cut_openings`.  
   - Steps 6→7 confirm this sequence for structural integrity.  

**Applicability**  
- **Required for `walls_with_openings`**: The chain `split_intersections → weld_endpoints → resolve_door_positions → trace_rooms → build_wall_footprints → extrude_walls → cut_openings` is necessary.  
- **Submission Condition**: `publish` is valid only when `walls_with_openings` is in inventory (step 8).  

**Unresolved Cases**  
- **Alternative Paths**: No evidence rules out reordering `stitch_sheets` or `calibrate_mosaic` (not used here).  
- **Resource Constraints**: Unclear if `work_units` depletion (from 12→5) affects generalizability.  

**Evidence-Based Exclusions**  
- **Irrelevant Steps**: `build_floor_slabs` and `calibrate_east/west_sheet` were unused, as the target was wall model delivery, not floor or calibration.  

**Trajectory Citations**  
- Observed in R14: All steps 1–8 succeeded, with `process_score` incrementing to 1.0 upon valid `publish`.
