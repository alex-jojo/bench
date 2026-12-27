# Complete Room Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model by resolving door positions, calibrating fragments, stitching sheets, and constructing walls/floors when required outputs are missing from the inventory.

## Possible Strategies
1. Resolve door positions using `resolve_door_positions` when `door_positions` is missing.
2. Calibrate east and west fragments with `calibrate_east_sheet` and `calibrate_west_sheet`.
3. Stitch fragments into an assembled plan using `stitch_sheets`.
4. Build floor slabs and walls using `build_floor_slabs` and `extrude_walls`.
5. Validate all required outputs before publishing.

## Retrieved Lessons
- **resolve-door-positions**: Required to generate `door_positions` when wall axes, room boundaries, and wall networks are available.
- **stitch_sheets**: Needed to register fragments in a common frame for assembled plan.
- **build_floor_slabs**: Directly produces `floor_slabs` when inputs are available.

## Execution Checklist
1. **Check inventory** for `door_positions`. If missing:
   - Use `resolve_door_positions` to locate scheduled openings in model coordinates.
   - Validate `door_positions` presence before proceeding.
2. **Calibrate fragments**:
   - Run `calibrate_east_sheet` to align east fragment.
   - Run `calibrate_west_sheet` to align west fragment.
3. **Stitch fragments**:
   - Use `stitch_sheets` to register east and west fragments in a common frame, producing `assembled_plan`.
4. **Build walls and floors**:
   - Use `build_floor_slabs` to generate floor slabs based on door positions and room boundaries.
   - Use `extrude_walls` to generate full-height wall solids.
5. **Validate and publish**:
   - Confirm `floor_slabs`, `assembled_plan`, and `wall_solids` are in confirmed inventory.
   - Call `publish` to export the complete model.

## Cautions
- Do not repeat completed processing (e.g., `calibrate_east_sheet` already ran).
- Ensure all inputs (e.g., `wall_network`, `room_boundaries`) are available before resolving door positions.
- Monitor work units and remaining calls to avoid exceeding limits.
- Only call `publish` when all required outputs (`floor_slabs`, `assembled_plan`, `wall_solids`) are confirmed.