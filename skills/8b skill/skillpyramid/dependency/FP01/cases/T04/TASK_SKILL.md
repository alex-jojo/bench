# Create Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with all scheduled openings cut by sequentially extruding wall footprints, resolving door positions, and cutting openings from wall solids.

## Possible Strategies
1. **Build Wall Footprints**: Use `build_wall_footprints` to create foundational wall structures from available source sheets.
2. **Extrude Walls**: Convert footprints into full-height wall solids using `extrude_walls`.
3. **Resolve Door Positions**: Locate openings in wall solids with `resolve_door_positions`.
4. **Cut Openings**: Apply resolved door positions to cut openings using `cut_openings`.
5. **Verify Inventory**: Confirm `walls_with_openings` is present before submission.

## Retrieved Lessons
- **Extrusion Sequence**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (from `dependency-fp01-r14`).
- **Dependency Chain**: `wall_solids` (from `extrude_walls`) is required for `resolve_door_positions` and `cut_openings` (from `dependency-fp01-r11`).
- **Inventory Checks**: Ensure `wall_network` and `wall_axes` are present in starting stock (from `modularized-floor-plan-assembly-schema`).

## Execution Checklist
- **Step 1**: Confirm `wall_footprints` exists in inventory. If not, execute `build_wall_footprints` using `source_sheets`.
- **Step 2**: Run `extrude_walls` to generate `wall_solids` from `wall_footprints`.
- **Step 3**: Use `resolve_door_positions` to determine opening locations based on `wall_solids`.
- **Step 4**: Apply `cut_openings` to `wall_solids` using `door_positions` to produce `walls_with_openings`.
- **Step 5**: Verify `walls_with_openings` is in confirmed inventory via `inspect`.
- **Step 6**: Submit final output using `publish` only if all required artifacts are present.

## Cautions
- **Missing Footprints**: If `wall_footprints` are absent, `extrude_walls` will fail. Use `build_wall_footprints` first.
- **Order Sensitivity**: Deviating from the sequence (e.g., cutting openings before extrusion) invalidates the workflow.
- **Inventory Validation**: Always check `inspect` before submission to ensure `walls_with_openings` is available.
- **Resource Limits**: Monitor `work_units` and `remaining_calls` to avoid exceeding constraints during processing.