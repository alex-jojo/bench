# Floor Plan Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room by calibrating drawing fragments, tracing room boundaries, and executing construction operations in sequence.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to establish metric standards.
2. **Assemble Plan**: Stitch fragments into an assembled plan using `stitch_sheets`.
3. **Extract Axes**: Identify wall axes with `extract_wall_axes`.
4. **Split Intersections**: Process axes at crossings with `split_intersections`.
5. **Weld Endpoints**: Join wall endpoints into a coherent network with `weld_endpoints`.
6. **Trace Rooms**: Identify room boundaries using `trace_rooms`.
7. **Resolve Openings**: Locate door positions with `resolve_door_positions`.
8. **Build Elements**: 
   - Extrude walls to create `wall_solids` using `extrude_walls`.
   - Cut openings in walls to produce `walls_with_openings` using `cut_openings`.
   - Build floor slabs using `build_floor_slabs`.

## Retrieved Lessons
- **model-construction-pipeline**: Sequential calibration, assembly, and spatial processing are critical for architectural models.
- **dependency-fp05-r02**: Wall network (`wall_network`) and room boundaries (`room_boundaries`) are prerequisites for `build_floor_slabs`.
- **dependency-fp05-r18**: Each step consumes 1 work unit; monitor remaining resources to avoid exceeding limits.

## Execution Checklist
1. **Calibrate East/West Sheets**: Run `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.
2. **Stitch Sheets**: Use `stitch_sheets` to create `assembled_plan` from `source_sheets`.
3. **Extract Wall Axes**: Execute `extract_wall_axes` to generate `wall_axes`.
4. **Split Intersections**: Run `split_intersections` to produce `split_axes`.
5. **Weld Endpoints**: Use `weld_endpoints` to create `wall_network`.
6. **Trace Rooms**: Run `trace_rooms` to generate `room_boundaries`.
7. **Resolve Door Positions**: Execute `resolve_door_positions` to map openings to model coordinates.
8. **Extrude Walls**: Use `extrude_walls` to create `wall_solids`.
9. **Cut Openings**: Run `cut_openings` to produce `walls_with_openings`.
10. **Build Floor Slabs**: Execute `build_floor_slabs` to generate `floor_slabs`.
11. **Publish**: Confirm `floor_slabs` is in the inventory and call `publish` to finalize delivery.

## Cautions
- **Resource Management**: Each step consumes 1 work unit; ensure remaining calls and work units are sufficient.
- **Sequential Dependency**: Missing any prior step (e.g., `wall_network` or `room_boundaries`) voids the candidate.
- **No Repeats**: Do not re-run completed operations; they permanently void the candidate.
- **Inventory Check**: Only call `publish` when all required outputs (`floor_slabs`) are confirmed in the inventory.
- **Starting Stock**: Reuse `assembled_plan`, `split_axes`, and `wall_axes` as needed, but avoid redundant calibration steps.