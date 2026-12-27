# Build Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using calibrated fragments, wall network data, and room boundaries.

## Possible Strategies
1. Calibrate east and west fragments to establish a unified coordinate system.
2. Stitch calibrated fragments into a unified plan.
3. Extract wall axes and split intersections to define structural elements.
4. Weld endpoints to create a coherent wall network.
5. Trace room boundaries to identify enclosed spaces.
6. Resolve door positions using wall axes and split intersections.
7. Build floor slabs using room boundaries and wall network data.

## Retrieved Lessons
- **Calibration and Stitching First**: Use `calibrate_east_sheet` and `calibrate_west_sheet` before `stitch_sheets` to ensure alignment (dependency-fp03-r12).
- **Wall Network as Foundation**: `weld_endpoints` creates the wall network required for `trace_rooms` (dependency-fp03-r20).
- **Door Positioning Dependency**: `resolve_door_positions` requires `wall_axes` and `split_axes` (dependency-fp03-r18).
- **Final Publication Check**: Use `publish` only when `floor_slabs`, `room_boundaries`, and `wall_solids` are confirmed (dependency-fp03-r12).

## Execution Checklist
1. **Calibrate Fragments**:
   - Run `calibrate_east_sheet` to produce `east_metric`.
   - Run `calibrate_west_sheet` to produce `west_metric`.

2. **Stitch Sheets**:
   - Use `stitch_sheets` to produce `assembled_plan`.

3. **Extract Wall Axes**:
   - Run `extract_wall_axes` to produce `wall_axes`.

4. **Split Intersections**:
   - Run `split_intersections` to produce `split_axes`.

5. **Weld Endpoints**:
   - Run `weld_endpoints` to produce `wall_network`.

6. **Trace Rooms**:
   - Run `trace_rooms` to produce `room_boundaries`.

7. **Resolve Door Positions**:
   - Run `resolve_door_positions` to produce `door_positions`.

8. **Build Floor Slabs**:
   - Run `build_floor_slabs` to produce `floor_slabs`.

9. **Publish**:
   - Use `publish` only when `floor_slabs`, `room_boundaries`, and `wall_solids` are confirmed in the inventory.

## Cautions
- **Order Matters**: Calibration and stitching must occur before tracing rooms or building slabs.
- **No Redundancy**: Do not repeat `calibrate_east_sheet`/`west_sheet` or `stitch_sheets` if already completed.
- **Dependency Checks**: Ensure `wall_axes`, `split_axes`, and `room_boundaries` are available before resolving doors or building slabs.
- **Publication Threshold**: `publish` is invalid unless all required artifacts (`floor_slabs`, `room_boundaries`, `wall_solids`) are confirmed.

Current observations and environment feedback always override this skill.