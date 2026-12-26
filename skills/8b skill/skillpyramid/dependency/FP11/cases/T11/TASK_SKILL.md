# Floor Slab Construction Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using an assembled architectural plan, requiring sequential processing of spatial data: room identification → wall network creation → floor slab generation.

## Possible Strategies
1. **Sequential Processing**: 
   - Extract wall axes from the assembled plan (`extract_wall_axes` → `wall_axes`)
   - Split axes at intersections (`split_intersections` → `split_axes`)
   - Weld endpoints into a wall network (`weld_endpoints` → `wall_network`)
   - Trace enclosed rooms using the wall network (`trace_rooms` → `room_boundaries`)
   - Build floor slabs based on room boundaries (`build_floor_slabs` → `floor_slabs`)
   - Publish the final deliverable once all artifacts are confirmed

## Retrieved Lessons
- **Calibration Dependency**: Starting stock includes `assembled_plan` (from `stitch_sheets`), eliminating the need to re-calibrate fragments. 
- **Wall Network Prerequisite**: `weld_endpoints` must precede `trace_rooms` to ensure wall connectivity for room boundary identification (validated in dependency-fp11-r13).
- **Publish Condition**: `publish` requires `floor_slabs` and all prior outputs (`room_boundaries`, `wall_network`, etc.) to be present in inventory.

## Execution Checklist
1. **Extract Wall Axes**: Use `extract_wall_axes` on `assembled_plan` to produce `wall_axes`  
2. **Split Axes**: Apply `split_intersections` to `wall_axes` for `split_axes`  
3. **Weld Endpoints**: Execute `weld_endpoints` on `split_axes` to form `wall_network`  
4. **Trace Rooms**: Run `trace_rooms` on `wall_network` to generate `room_boundaries`  
5. **Build Floor Slabs**: Use `build_floor_slabs` with `room_boundaries` to produce `floor_slabs`  
6. **Publish**: Submit via `publish` once `floor_slabs` is confirmed in inventory  

## Cautions
- **Missing Inputs**: If any prior output (e.g., `wall_network`) is absent, subsequent steps will fail.  
- **Calibration Assumption**: Starting stock includes calibrated fragments (`east_metric`, `west_metric`), so re-calibration is unnecessary.  
- **Submission Dependency**: `publish` requires all intermediate outputs (`room_boundaries`, `wall_network`, etc.) to be present.  
- **Work Unit Limit**: Ensure sufficient work units (12 available) for all operations; no single step exceeds resource limits.  

Current observations and environment feedback always override this skill.