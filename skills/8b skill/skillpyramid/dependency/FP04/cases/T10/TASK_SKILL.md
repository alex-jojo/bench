# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates from source sheets through sequential processing of wall networks and opening analysis.

## Possible Strategies
1. Stitch source sheets into an assembled plan
2. Calibrate fragments for metric alignment
3. Extract and process wall axes
4. Create wall network topology
5. Generate wall solids and openings
6. Resolve door positions from openings

## Retrieved Lessons
- **Mandatory Sequence**: `stitch_sheets` → `calibrate_mosaic` → `split_intersections` → `weld_endpoints` → `extract_wall_axes` → `trace_rooms` → `resolve_door_positions` (from dependency-fp04-r01)
- **Publication Requirement**: `resolve_door_positions` must precede `publish` (from dependency-fp04-r13)
- **Dependency Chain**: `wall_network` (from `split_intersections`/`weld_endpoints`) is required for `trace_rooms` (from dependency-fp04-r10)
- **Critical Outputs**: `room_boundaries` (from `trace_rooms`) enables `resolve_door_positions` (from dependency-fp04-r02)

## Execution Checklist
1. **Confirm Source Sheets**: Verify `source_sheets` is in starting_stock
2. **Stitch Sheets**: Execute `stitch_sheets` to produce `assembled_plan`
3. **Calibrate Mosaic**: Run `calibrate_mosaic` to create `metric_mosaic`
4. **Process Axes**: 
   - Execute `split_intersections` → `weld_endpoints` → `extract_wall_axes`
   - Confirm `split_axes` and `wall_axes` are available
5. **Build Wall Network**: Run `weld_endpoints` to generate `wall_network`
6. **Generate Wall Solids**: Execute `extrude_walls` to produce `wall_solids`
7. **Trace Rooms**: Run `trace_rooms` to create `room_boundaries`
8. **Resolve Positions**: Execute `resolve_door_positions` to generate `door_positions`
9. **Final Validation**: 
   - Confirm `door_positions` is in inventory
   - Ensure all required outputs (`walls_with_openings`, `floor_slabs`, etc.) are present
10. **Publish**: Use `publish` to deliver `door_positions` when all dependencies are satisfied

## Cautions
- Missing `assembled_plan` or `metric_mosaic` will prevent proper calibration
- `resolve_door_positions` requires `room_boundaries` (from `trace_rooms`) and `wall_network`
- Omitting `split_intersections`/`weld_endpoints` will invalidate wall network topology
- Publication fails without `door_positions` (from dependency-fp04-r13)
- Ensure all required outputs are present before final submission

Current observations and environment feedback always override this skill.