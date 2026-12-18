

# Floor-Plan Model Construction Skill for FP06

## Application Procedure
1. **Assemble Plan & Calibrate Mosaic**  
   - Execute `stitch_sheets` to produce `assembled_plan`.  
   - Execute `calibrate_mosaic` to produce `metric_mosaic`.  

2. **Generate Wall Network**  
   - Execute `extract_wall_axes` to produce `wall_axes`.  
   - Execute `split_intersections` to produce `split_axes`.  
   - Execute `weld_endpoints` to produce `wall_network`.  

3. **Create Wall Solids**  
   - Execute `build_wall_footprints` to produce `wall_footprints`.  
   - Execute `extrude_walls` to produce `wall_solids`.  

4. **Resolve Door Positions**  
   - Execute `resolve_door_positions` to produce `door_positions` (requires `wall_solids`).  

5. **Cut Openings**  
   - Execute `cut_openings` to produce `walls_with_openings` (requires `wall_solids` and `door_positions`).  

6. **Trace Rooms**  
   - Execute `trace_rooms` to produce `room_boundaries` (requires `wall_network`).  

7. **Build Floor Slabs**  
   - Execute `build_floor_slabs` to produce `floor_slabs` (requires `room_boundaries`).  

8. **Publish**  
   - Execute `publish` only if all outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed.  

---

## Conditional Rules
- **Prerequisites**:  
  - `assembled_plan` and `metric_mosaic` must be present in starting_stock.  
  - `wall_network` is required for `trace_rooms` and `build_floor_slabs`.  
  - `wall_solids` is required for `resolve_door_positions` and `cut_openings`.  

- **Dependency Chain**:  
  - `split_intersections` and `weld_endpoints` are mandatory to form `wall_network`.  
  - `extrude_walls` must precede `resolve_door_positions` and `cut_openings`.  
  - `trace_rooms` must occur after `cut_openings` to define room boundaries.  
  - `build_floor_slabs` requires `room_boundaries` from `trace_rooms`.  

- **Tool-Specific Constraints**:  
  - `resolve_door_positions` cannot generate `door_positions` without `wall_solids`.  
  - `cut_openings` fails if `walls_with_openings` is missing.  
  - `build_floor_slabs` is invalid without `room_boundaries`.  

- **Submission Rule**:  
  - `publish` is only valid if all deliverables (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are present.  

---

## Unresolved Cases
1. **Alternative Sequences**:  
   - Could `trace_rooms` be executed before `cut_openings`? Trajectory R10 shows `trace_rooms` after `cut_openings`, but this is untested.  
   - Could `split_intersections` or `weld_endpoints` be skipped if `wall_network` is precomputed? Starting_stock for FP06 includes `wall_network`, but this is not validated.  

2. **Tool Redundancy**:  
   - Is `build_wall_footprints` strictly required if `wall_solids` are already present? Trajectory R18 confirms it is necessary for FP06.  
   - Could `floor_slabs` be generated without `room_boundaries` using `wall_network`? R02 explicitly rules this out.  

3. **Calibration Exceptions**:  
   - Does `metric_mosaic` replace the need for `calibrate_east_sheet`/`calibrate_west_sheet`? FP06’s starting_stock includes `metric_mosaic`, but this is untested in other instances.  

4. **Publication Failures**:  
   - Could missing `floor_slabs` (not `walls_with_openings`) cause publication rejection? R17 confirms this is a critical failure.  

---

## Notes
- All steps are mandatory for FP06 based on observed trajectories (R01–R20).  
- Reordering steps or skipping tools may void the workflow, as seen in failed trajectories (e.g., R04, R09).  
- Starting_stock for FP06 includes `assembled_plan`, `metric_mosaic`, and `wall_network`, which are critical for dependency resolution.