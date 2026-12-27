# Resolve Door Positions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates using wall axes and room boundaries, ensuring alignment with the architectural model's spatial data.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align drawing fragments if not already calibrated in the starting stock.  
2. **Stitch Plan**: Use `stitch_sheets` to unify fragments into an `assembled_plan` if required.  
3. **Extract Axes**: Run `extract_wall_axes` to identify wall axes across the plan.  
4. **Split Intersections**: Use `split_intersections` to process axis crossings if not already resolved.  
5. **Trace Rooms**: Execute `trace_rooms` to define room boundaries from the wall network.  
6. **Resolve Doors**: Apply `resolve_door_positions` to map scheduled openings to model coordinates.  
7. **Finalize**: Use `publish` to submit `door_positions` once all artifacts are confirmed.

## Retrieved Lessons
- **resolve-door-positions**: Directly locates door openings using wall axes and room boundaries.  
- **floor-plan-model-construction**: Orchestrates sequential steps for model assembly, ensuring dependencies like `wall_axes` and `room_boundaries` are met.  
- **floor-plan-model-orchestration**: Coordinates validation and publication, emphasizing the need for complete artifact sets before `publish`.

## Execution Checklist
1. **Inspect Inventory**: Use `inspect` to verify `wall_axes` and `room_boundaries` are available.  
2. **Confirm Prerequisites**: Ensure `wall_axes` (from `extract_wall_axes`) and `room_boundaries` (from `trace_rooms`) are present in `available_outputs`.  
3. **Resolve Door Positions**: Execute `resolve_door_positions` to generate `door_positions`.  
4. **Validate Output**: Inspect again to confirm `door_positions` is in the inventory.  
5. **Submit**: Use `publish` to finalize the deliverable, ensuring all required artifacts (`door_positions`) are confirmed.

## Cautions
- **Prerequisite Check**: Avoid calling `resolve_door_positions` without confirmed `wall_axes` and `room_boundaries`.  
- **Single-Use Processing**: `resolve_door_positions` is irreversible; do not repeat if already executed.  
- **Resource Constraints**: Ensure sufficient `work_units` (at least 1) and `release_candidates` (at least 1) are available.  
- **Failure Handling**: If `resolve_door_positions` fails, the task is voided, and no further steps can proceed.  
- **Environment Feedback**: Always override the skill with current observations and inventory updates.  

Current observations and environment feedback always override this skill.