# Floor Slab Generation for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room by sequentially processing wall axes, room boundaries, and door openings, ensuring all required outputs are produced and validated.

## Possible Strategies
1. Calibrate east and west fragments to establish a common coordinate system.
2. Stitch the calibrated fragments into a unified plan.
3. Trace room boundaries to define enclosed spaces.
4. Process wall axes and intersections to create a coherent wall network.
5. Extrude walls to generate full-height solids.
6. Resolve door positions in model coordinates.
7. Cut openings in wall solids to create walls_with_openings.
8. Build floor slabs based on room boundaries.
9. Publish the final deliverable once all outputs are confirmed.

## Retrieved Lessons
- **sequential-floor-plan-construction**: Workflow structure for assembling floor plans through sequential wall, room, and opening processing.
- **dependency-fp12-r15**: Validated sequence of `weld_endpoints`, `trace_rooms`, and `build_floor_slabs` when wall network and room boundaries are established.
- **dependency-fp12-r16**: Explicit call to `build_floor_slabs` is required to generate `floor_slabs`; missing calls lead to publication failures.
- **dependency-fp12-r03**: `build_floor_slabs` requires `room_boundaries` and `wall_network` as prerequisites.

## Execution Checklist
1. **Calibrate Fragments**: 
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.
   - Stitch sheets with `stitch_sheets` to create `assembled_plan`.

2. **Trace Rooms**: 
   - Extract wall axes with `extract_wall_axes` and split intersections with `split_intersections`.
   - Weld endpoints into a wall network using `weld_endpoints`.
   - Trace room boundaries with `trace_rooms` to produce `room_boundaries`.

3. **Process Walls**: 
   - Extrude walls to generate `wall_solids` using `extrude_walls`.
   - Resolve door positions with `resolve_door_positions` to create `door_positions`.

4. **Cut Openings**: 
   - Cut scheduled openings in wall solids with `cut_openings` to produce `walls_with_openings`.

5. **Build Floor Slabs**: 
   - Use `build_floor_slabs` to generate `floor_slabs` based on `room_boundaries` and `wall_network`.

6. **Publish**: 
   - Confirm all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are in the inventory.
   - Use `publish` to export the deliverable and end the work order.

## Cautions
- Ensure `build_floor_slabs` is explicitly called after `room_boundaries` and `wall_network` are confirmed.
- Avoid redundant processing of already completed steps.
- Verify that all required inputs (e.g., `room_boundaries`, `wall_network`) are available before proceeding.
- Monitor work units and remaining calls to optimize resource usage.
- If `publish` fails, recheck the inventory for missing outputs and retry the sequence.

Current observations and environment feedback always override this skill.