# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` output for a floor-plan model by resolving scheduled openings in model coordinates, using assembled plan data and metric calibration.

## Possible Strategies
1. **Dependency Chain**: Ensure `wall_solids` (from `extrude_walls`) and `room_boundaries` (from `trace_rooms`) are available before calling `resolve_door_positions`.
2. **Inventory Check**: Use `inspect` to confirm presence of `assembled_plan`, `metric_mosaic`, and required intermediate outputs like `wall_solids`.
3. **Optimized Workflow**: Execute only missing steps from the structural assembly path to generate prerequisites for door positioning.

## Retrieved Lessons
- **dependency-fp04-r13**: `resolve_door_positions` is mandatory for `door_positions` and must follow `extrude_walls` and `trace_rooms`.
- **floor-plan-model-assembly-schema**: Structural path (`extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms`) must complete before functional path (`extrude_walls` → `resolve_door_positions` → `cut_openings`).
- **dependency-fp04-r16**: `build_floor_slabs` and `build_wall_footprints` are prerequisites for `extrude_walls` to generate `wall_solids`.

## Execution Checklist
1. **Verify Starting Stock**:
   - Confirm `assembled_plan` and `metric_mosaic` are available (already in starting_stock).
   - Use `inspect` to check for existing `wall_solids` or `room_boundaries`.

2. **Generate Structural Dependencies** (if missing):
   - **Extract Wall Axes**: Run `extract_wall_axes` to get `wall_axes`.
   - **Split Intersections**: Use `split_intersections` to produce `split_axes`.
   - **Weld Endpoints**: Execute `weld_endpoints` to create `wall_network`.
   - **Trace Rooms**: Call `trace_rooms` to generate `room_boundaries`.

3. **Build Wall Solids**:
   - **Construct Wall Footprints**: Run `build_wall_footprints` to get `wall_footprints`.
   - **Extrude Walls**: Execute `extrude_walls` to produce `wall_solids`.

4. **Resolve Door Positions**:
   - Call `resolve_door_positions` using `wall_solids` and `room_boundaries` as inputs to generate `door_positions`.

5. **Publish Deliverable**:
   - Confirm `door_positions` is in inventory.
   - Use `publish` to submit the work order.

## Cautions
- **Redundant Processing**: Avoid re-running steps like `stitch_sheets` or `calibrate_mosaic` if `assembled_plan` and `metric_mosaic` are already in starting_stock.
- **Order Constraints**: `resolve_door_positions` must follow `extrude_walls` and `trace_rooms`; reordering may invalidate dependencies.
- **Resource Limits**: Prioritize steps with high work-unit cost (e.g., `extrude_walls`) to stay within 12 work_units and 14 remaining calls.

Current observations and environment feedback always override this skill.