

### Reusable Skill for Floor-Plan Processing

**Rule:**  
To deliver a target output, execute prerequisite processing steps in a specific order, ensuring all required artifacts are generated before submission. The required sequence depends on the deliverable:

1. **Door-position table (`door_positions`)**:  
   - Process wall axes (`extract_wall_axes`, `split_intersections`, `weld_endpoints`) → build wall footprints (`build_wall_footprints`) → trace rooms (`trace_rooms`) → resolve door positions (`resolve_door_positions`).  
   - *Example*: Trajectory R01, R07 (successful); R03 (failed due to missing `resolve_door_positions`).

2. **Room floors (`floor_slabs`)**:  
   - Same as above up to `trace_rooms`, then build floor slabs (`build_floor_slabs`).  
   - *Example*: Trajectory R02, R12 (successful); R08 (failed due to missing `build_floor_slabs`).

3. **Complete model (`complete_model`)**:  
   - Extrude walls (`extrude_walls`) → resolve door positions (`resolve_door_positions`) → cut openings (`cut_openings`).  
   - *Example*: Trajectory R05, R10, R13, R16, R19, R20 (successful); R03, R04 (failed due to missing `cut_openings` or `extrude_walls`).

**Unresolved Alternatives:**  
- `calibrate_mosaic` is optional if `metric_mosaic` is already in starting_stock (e.g., R02 vs. R06).  
- `stitch_sheets` is only needed if `assembled_plan` is missing (e.g., R06).  

**Validation:**  
Before `publish`, confirm the target output is in `available_outputs`. Failed submissions (e.g., R03, R04) often lack required artifacts like `walls_with_openings` or `floor_slabs`.