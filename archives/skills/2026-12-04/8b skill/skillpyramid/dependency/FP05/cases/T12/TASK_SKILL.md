# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with floors and walls, including all scheduled door openings, using available drawing fragments and metric calibrations.

## Possible Strategies
1. Verify required outputs are in inventory
2. Construct full-height wall solids
3. Cut door openings using resolved positions
4. Build floor slabs from room boundaries
5. Calibrate assembled drawing for final output

## Retrieved Lessons
- **Mandatory Components**: `build_floor_slabs` and `extrude_walls` are required for `complete_model` (dependency-fp05-r19)
- **Dependency Order**: 
  - `extrude_walls` → `resolve_door_positions` → `cut_openings` (dependency-fp05-r09)
  - `trace_rooms` → `build_floor_slabs` (dependency-fp05-r12)
- **Wall Network**: `wall_network` is already available in starting_stock, so skip `split_intersections`/`weld_endpoints`

## Execution Checklist
- **Initial Inspection**: Use `inspect` to confirm inventory contains `assembled_plan`, `door_positions`, `wall_network`, and other starting_stock items
- **Verify Missing Outputs**: Check for presence of `floor_slabs`, `wall_solids`, and `walls_with_openings` in inventory
- **Extrude Walls**: If `wall_solids` missing, execute `extrude_walls` (requires `wall_footprints` from starting_stock)
- **Cut Openings**: Execute `cut_openings` (requires `wall_solids` and `door_positions` from starting_stock)
- **Build Floor Slabs**: Execute `build_floor_slabs` (requires `room_boundaries` from starting_stock)
- **Final Calibration**: Execute `calibrate_mosaic` to align assembled drawing
- **Publish**: Use `publish` when all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`) are confirmed in inventory

## Cautions
- Do not repeat completed processing steps (e.g., re-extrude walls)
- Ensure `wall_network` is formed before door positioning (already satisfied by starting_stock)
- Verify metric calibration (`calibrate_mosaic`) before final assembly
- Monitor remaining calls and work units to avoid exceeding limits
- If `walls_with_openings` is missing, prioritize `cut_openings` before publishing

Current observations and environment feedback always override this skill.