# Floor Slab Construction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs (`floor_slabs`) for all enclosed rooms by sequentially processing source sheets into room boundaries and constructing slabs.

## Possible Strategies
1. **Calibration and Assembly**: Calibrate east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) to produce `assembled_plan` via `stitch_sheets`.
2. **Wall Network Formation**: Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a coherent `wall_network`.
3. **Room Boundaries and Floor Slabs**: Trace rooms (`trace_rooms`) to identify `room_boundaries`, then build floor slabs (`build_floor_slabs`) using these boundaries.

## Retrieved Lessons
- **Calibration Dependency**: `calibrate_east_sheet` and `calibrate_west_sheet` must precede `stitch_sheets` to align fragments (from `dependency-fp11-r01`).
- **Sequential Processing**: `weld_endpoints` must precede `trace_rooms` to form `wall_network` (from `dependency-fp11-r13`).
- **Room Boundaries Requirement**: `floor_slabs` requires `room_boundaries` as input (from `dependency-fp11-r20`).

## Execution Checklist
1. **Calibrate Fragments**:  
   - Check if `east_metric` and `west_metric` exist. If not, execute `calibrate_east_sheet` and `calibrate_west_sheet`.  
   - Use `stitch_sheets` to produce `assembled_plan` (requires both calibrated fragments).  

2. **Extract Wall Axes**:  
   - Execute `extract_wall_axes` on `assembled_plan` to generate `wall_axes`.  

3. **Split Intersections**:  
   - Run `split_intersections` on `wall_axes` to create `split_axes`.  

4. **Weld Endpoints**:  
   - Use `weld_endpoints` on `split_axes` to form `wall_network`.  

5. **Trace Rooms**:  
   - Execute `trace_rooms` on `wall_network` to produce `room_boundaries`.  

6. **Build Floor Slabs**:  
   - Run `build_floor_slabs` using `room_boundaries` to generate `floor_slabs`.  

7. **Final Validation**:  
   - Use `inspect` to confirm `floor_slabs` is in the inventory.  
   - If confirmed, execute `publish` to submit the deliverable.  

## Cautions
- **Missing Calibration**: Without `east_metric` and `west_metric`, `stitch_sheets` cannot produce `assembled_plan`, blocking subsequent steps.  
- **Order Sensitivity**: Skipping `weld_endpoints` or `trace_rooms` will prevent `floor_slabs` generation.  
- **Resource Limits**: Ensure work units (`work_units`: 12) are sufficient for all steps (each tool consumes 1 work unit).  
- **Submission Dependency**: `publish` requires `floor_slabs` to be in the inventory; missing outputs will fail submission.  

Current observations and environment feedback always override this skill.