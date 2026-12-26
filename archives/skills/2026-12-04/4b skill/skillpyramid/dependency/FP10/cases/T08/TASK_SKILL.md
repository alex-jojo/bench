# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room in a plan by calibrating fragments, assembling the plan, tracing room boundaries, and generating structural outputs.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to prepare individual drawing fragments for alignment.  
2. **Assemble Plan**: Stitch fragments into a unified plan using `stitch_sheets` to create `assembled_plan`.  
3. **Identify Rooms**: Trace room boundaries via `trace_rooms` to generate `room_boundaries`.  
4. **Prepare Walls**: Extract and split wall axes with `extract_wall_axes` and `split_intersections` to create `split_axes`.  
5. **Build Structure**: Extrude walls into full-height solids using `extrude_walls` to produce `wall_solids`.  
6. **Resolve Openings**: Use `resolve_door_positions` to locate door openings in model coordinates.  
7. **Finalize Slabs**: Execute `build_floor_slabs` to generate `floor_slabs` as the deliverable.  

## Retrieved Lessons
- **Room Identification**: `trace_rooms` requires `wall_axes` and `split_axes` (from `split_intersections`) to define room boundaries.  
- **Plan Assembly**: `stitch_sheets` is critical for combining fragments into a unified `assembled_plan` before structural steps.  
- **Resource Management**: Ensure `work_units` are allocated for each step, as processing is single-use and irreversible.  

## Execution Checklist
1. **Calibrate East/West Sheets**:  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to prepare fragments.  
   - Confirm `east_metric` and `west_metric` are in the inventory.  
2. **Stitch Sheets**:  
   - Run `stitch_sheets` to create `assembled_plan`.  
   - Verify `assembled_plan` is confirmed in `available_outputs`.  
3. **Trace Rooms**:  
   - Execute `trace_rooms` to generate `room_boundaries`.  
   - Ensure `wall_axes` and `split_axes` are available.  
4. **Extract/Split Axes**:  
   - Use `extract_wall_axes` to produce `wall_axes`.  
   - Run `split_intersections` to generate `split_axes`.  
5. **Extrude Walls**:  
   - Apply `extrude_walls` to create `wall_solids`.  
   - Confirm `wall_solids` are in the inventory.  
6. **Resolve Door Positions**:  
   - Use `resolve_door_positions` to generate `door_positions`.  
   - Validate `door_positions` are confirmed.  
7. **Build Floor Slabs**:  
   - Execute `build_floor_slabs` to produce `floor_slabs`.  
   - Check `floor_slabs` is in `available_outputs`.  
8. **Publish**:  
   - Use `publish` only when all required outputs (`floor_slabs`) are confirmed.  

## Cautions
- **No Redundancy**: Avoid repeating steps like `build_floor_slabs` after `floor_slabs` is already produced.  
- **Input Verification**: Ensure all prerequisites (e.g., `room_boundaries`, `wall_solids`) are present before proceeding.  
- **Work Units**: Track consumption strictly; zero work units prevent processing.  
- **Sequence Dependency**: Missing `split_intersections` or `trace_rooms` voids the candidate.  
- **Final Check**: Only call `publish` when `floor_slabs` is confirmed in the inventory.  
Current observations and environment feedback always override this skill.