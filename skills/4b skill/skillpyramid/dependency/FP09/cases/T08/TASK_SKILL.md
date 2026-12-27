# Floor-Plan Floor-Slab Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs for every enclosed room by sequentially calibrating fragments, assembling the plan, tracing room boundaries, and generating structural outputs.

## Possible Strategies
1. **Calibrate Fragments**: Align east/west sheets using `calibrate_east_sheet`/`calibrate_west_sheet` (if not in starting stock).  
2. **Assemble Plan**: Combine fragments via `stitch_sheets` to create `assembled_plan`.  
3. **Extract Axes**: Identify wall axes with `extract_wall_axes`.  
4. **Split Intersections**: Process axes at junctions with `split_intersections`.  
5. **Weld Endpoints**: Unify wall endpoints into a network via `weld_endpoints`.  
6. **Trace Rooms**: Define room boundaries with `trace_rooms`.  
7. **Build Structures**: Generate floor slabs (`build_floor_slabs`) and wall footprints (`build_wall_footprints`).  
8. **Resolve Doors**: Locate openings with `resolve_door_positions`.  
9. **Cut Openings**: Modify walls with `cut_openings` to include door placements.  
10. **Publish Model**: Finalize with `publish` after all artifacts are confirmed.  

## Retrieved Lessons
- **floor-plan-modeling-sequence**: Integrates calibration, stitching, and structural steps.  
- **sequential-floor-plan-modeling-workflow**: Ensures sequential processing and dependency checks.  
- **dependency-fp09-r11**: Confirms `build_floor_slabs` requires `room_boundaries` and `wall_network`.  
- **dependency-fp09-r20**: Validates `build_floor_slabs` is the sole method for `floor_slabs` under this task.  

## Execution Checklist
1. **Calibrate Fragments**:  
   - Use `calibrate_east_sheet` if `east_metric` is not in starting stock.  
   - Use `calibrate_west_sheet` if `west_metric` is not in starting stock.  
2. **Stitch Plan**:  
   - Run `stitch_sheets` to create `assembled_plan`.  
3. **Extract Axes**:  
   - Execute `extract_wall_axes` to get `wall_axes`.  
4. **Split Intersections**:  
   - Process `split_intersections` to generate `split_axes`.  
5. **Weld Endpoints**:  
   - Use `weld_endpoints` to create `wall_network`.  
6. **Trace Rooms**:  
   - Run `trace_rooms` to define `room_boundaries`.  
7. **Build Floor Slabs**:  
   - Execute `build_floor_slabs` to generate `floor_slabs`.  
8. **Resolve Doors**:  
   - Use `resolve_door_positions` to locate door openings.  
9. **Cut Openings**:  
   - Run `cut_openings` to modify walls with door placements.  
10. **Publish Model**:  
    - Call `publish` only when `floor_slabs` is confirmed in `available_outputs`.  

## Cautions
- **No Redundant Processing**: Skip steps if required outputs (e.g., `east_metric`, `west_metric`) are already in starting stock.  
- **Inventory Consistency**: Ensure all dependencies (e.g., `room_boundaries`, `wall_network`) are confirmed before proceeding.  
- **Dependency Order**: Follow the sequence of `trace_rooms` → `build_floor_slabs` to avoid voiding candidates.  
- **Single-Use Tools**: Reuse confirmed outputs (e.g., `assembled_plan`) but avoid reapplying tools to already processed artifacts.  
- **Calibration Check**: If `east_metric`/`west_metric` are in starting stock, skip calibration steps to save work units.  
- **Final Validation**: `publish` is only valid when all required outputs (`floor_slabs`) are in `available_outputs`.  

Current observations and environment feedback always override this skill.