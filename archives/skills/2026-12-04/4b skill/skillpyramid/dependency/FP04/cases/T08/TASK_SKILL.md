# Floor-Plan Floor-Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room by decomposing spatial relationships (walls, rooms, openings) through sequential tool chains and iterative refinement.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to prepare source sheets for assembly.
2. **Stitch Plan**: Combine calibrated fragments into a unified plan using `stitch_sheets`.
3. **Calibrate Mosaic**: Align the assembled plan with metric standards via `calibrate_mosaic`.
4. **Extract Axes**: Define wall axes with `extract_wall_axes`.
5. **Split Intersections**: Refine axes at crossings with `split_intersections`.
6. **Weld Endpoints**: Join coincident endpoints into a wall network using `weld_endpoints`.
7. **Trace Rooms**: Identify room boundaries with `trace_rooms`.
8. **Resolve Doors**: Locate openings in model coordinates via `resolve_door_positions`.
9. **Extrude Walls**: Generate full-height walls with `extrude_walls`.
10. **Cut Openings**: Modify walls to include scheduled openings using `cut_openings`.
11. **Build Slabs**: Generate floor slabs via `build_floor_slabs`.
12. **Publish**: Export the final deliverable with `publish`.

## Retrieved Lessons
- **comprehensive-floor-plan-modeling**: Follow spatial decomposition workflow (walls → rooms → slabs).
- **dependency-fp04-r03**: Ensure `wall_axes` → `split_axes` → `wall_network` → `room_boundaries` → `floor_slabs`.
- **dependency-fp04-r16**: Optimize resource use (work units, calls) by avoiding redundant steps.

## Execution Checklist
1. Confirm `source_sheets` are available in `available_outputs`.
2. Call `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.
3. Use `stitch_sheets` to create `assembled_plan`.
4. Apply `calibrate_mosaic` to generate `metric_mosaic`.
5. Execute `extract_wall_axes` to produce `wall_axes`.
6. Run `split_intersections` to get `split_axes`.
7. Call `weld_endpoints` to generate `wall_network`.
8. Use `trace_rooms` to obtain `room_boundaries`.
9. Apply `resolve_door_positions` to get `door_positions`.
10. Execute `extrude_walls` to produce `wall_solids`.
11. Run `cut_openings` to generate `walls_with_openings`.
12. Call `build_floor_slabs` to create `floor_slabs`.
13. Verify `floor_slabs` is in `available_outputs` before calling `publish`.

## Cautions
- Avoid recalibrating already calibrated sheets (e.g., `calibrate_east_sheet` if `east_metric` is already present).
- Ensure `trace_rooms` precedes `build_floor_slabs` to define room boundaries.
- Monitor work units and calls to prevent resource exhaustion for multi-room operations.
- If `room_boundaries` are missing, retrace rooms using `trace_rooms`.
- Only call `publish` when all required outputs (`floor_slabs`) are confirmed in `available_outputs`.