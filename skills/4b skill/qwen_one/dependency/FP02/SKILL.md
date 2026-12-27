

### Skill: Sequential Processing for Floor-Plan Deliverables  
**Rules and Applicability:**  
1. **Calibrate Mosaic First**: For door-position deliverables, start with `calibrate_mosaic` to align fragments.  
   - **Counterexample**: R02 failed because it skipped `calibrate_mosaic` (required for door_positions).  
2. **Extract Axes and Split Intersections**: For wall/room models, use `extract_wall_axes` → `split_intersections` → `weld_endpoints` to prepare wall networks.  
   - **Counterexample**: R07 failed due to missing `weld_endpoints` (critical for door_positions).  
3. **Resolve Door Positions**: Always follow `resolve_door_positions` before cutting openings or building slabs.  
   - **Counterexample**: R03 failed because it skipped `cut_openings` after resolving doors.  
4. **Build Floor Slabs After Tracing Rooms**: For floor_slabs, trace rooms (`trace_rooms`) before `build_floor_slabs`.  
   - **Counterexample**: R04 failed due to missing `trace_rooms` for floor_slabs.  
5. **Complete Model Requires All Stages**: For `complete_model`, sequence:  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs`.  
   - **Counterexample**: R16 failed due to missing `build_floor_slabs` for complete_model.  

**Unresolved Alternatives**:  
- **Stitch Sheets**: In R10, `stitch_sheets` was used early but failed due to missing `calibrate_mosaic` (required for metric alignment).  
- **Calibrate Fragments**: For east/west sheets, `calibrate_east_sheet` and `calibrate_west_sheet` are critical before `stitch_sheets` (R01 vs. R10).  

**Key Pattern**:  
- **Order Matters**: Steps must be executed in dependency order (e.g., `calibrate_mosaic` → `extract_wall_axes`).  
- **Missing Steps**: Any skipped step (e.g., `cut_openings` for walls_with_openings) leads to publication rejection.  
- **Reuse Outputs**: Reuse `assembled_plan` and `metric_mosaic` from starting stock to avoid redundant processing.  

**Example Workflow for `door_positions`**:  
1. `calibrate_mosaic`  
2. `extract_wall_axes`  
3. `split_intersections`  
4. `weld_endpoints`  
5. `resolve_door_positions`  
6. `publish`  

**Example Workflow for `complete_model`**:  
1. `build_wall_footprints`  
2. `extrude_walls`  
3. `resolve_door_positions`  
4. `cut_openings`  
5. `trace_rooms`  
6. `build_floor_slabs`  
7. `publish`  

This skill ensures minimal calls by adhering to dependency chains and avoiding redundant operations, validated across 10+ successful trajectories.