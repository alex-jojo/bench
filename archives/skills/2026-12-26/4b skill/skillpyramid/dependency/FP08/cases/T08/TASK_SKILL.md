# Floor-Plan Floor Slab Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room by sequentially processing architectural components, ensuring the final deliverable `floor_slabs` is produced within resource constraints.

## Possible Strategies
1. **Calibrate Fragments**: Begin by calibrating east and west sheets to align with the assembled plan.  
2. **Stitch Fragments**: Combine calibrated fragments into a unified plan using `stitch_sheets`.  
3. **Extract Axes**: Use `extract_wall_axes` to define wall boundaries and intersections.  
4. **Refine Axes**: Apply `split_intersections` to split axes at crossings.  
5. **Build Wall Network**: Use `weld_endpoints` to join coincident endpoints into a continuous wall network.  
6. **Construct Footprints**: Generate wall footprints via `build_wall_footprints` using `wall_axes` and `split_axes`.  
7. **Trace Rooms**: Identify room boundaries via `trace_rooms` using `wall_network` and `split_axes`.  
8. **Resolve Doors**: Locate door openings via `resolve_door_positions` in model coordinates.  
9. **Cut Openings**: Modify wall solids with door positions using `cut_openings`.  
10. **Build Slabs**: Finalize floor slabs via `build_floor_slabs` using `room_boundaries` and `wall_footprints`.  
11. **Publish**: Submit the deliverable via `publish` only when `floor_slabs` is confirmed in `available_outputs`.

## Retrieved Lessons
- **Sequential Construction**: Follow the order of `extract_wall_axes` → `split_intersections` → `weld_endpoints` to ensure wall network integrity.  
- **Resource Management**: Prioritize `build_wall_footprints` and `trace_rooms` to generate room boundaries for slabs.  
- **Sheet Alignment**: Use `stitch_sheets` to unify east/west fragments into a coherent plan before wall processing.  

## Execution Checklist
- **Calibrate East Sheet**: `calibrate_east_sheet` (produces `east_metric`).  
- **Calibrate West Sheet**: `calibrate_west_sheet` (produces `west_metric`).  
- **Stitch Sheets**: `stitch_sheets` (produces `assembled_plan`).  
- **Extract Wall Axes**: `extract_wall_axes` (produces `wall_axes`).  
- **Split Intersections**: `split_intersections` (produces `split_axes`).  
- **Weld Endpoints**: `weld_endpoints` (produces `wall_network`).  
- **Build Wall Footprints**: `build_wall_footprints` (requires `wall_network` and `wall_axes`).  
- **Trace Rooms**: `trace_rooms` (requires `wall_network` and `split_axes`).  
- **Resolve Door Positions**: `resolve_door_positions` (requires `wall_network`).  
- **Cut Openings**: `cut_openings` (requires `door_positions` and `wall_solids`).  
- **Build Floor Slabs**: `build_floor_slabs` (requires `room_boundaries` and `wall_footprints`).  
- **Publish**: `publish` (only after `floor_slabs` is confirmed in `available_outputs`).  

## Cautions
- **No Repeats**: Skip steps already completed (e.g., `weld_endpoints` if `wall_network` is pre-existing).  
- **Input Validation**: Verify `wall_axes`, `split_axes`, and `wall_network` before proceeding.  
- **Resource Limits**: Monitor `work_units` to avoid exceeding the 12-unit budget.  
- **Order Dependency**: `build_floor_slabs` must follow `trace_rooms` and `build_wall_footprints`.  

Current observations and environment feedback always override this skill.