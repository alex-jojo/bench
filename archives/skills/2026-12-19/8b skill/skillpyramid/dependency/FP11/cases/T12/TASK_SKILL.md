# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated floors, walls, and door openings using sequential dependency resolution from fragmented drawings.

## Possible Strategies
1. Verify prerequisite outputs (`assembled_plan`, `door_positions`) from starting stock
2. Build floor slabs using `room_boundaries` from starting stock
3. Extrude walls from `wall_footprints` to create `wall_solids`
4. Resolve door positions using `wall_network` and `room_boundaries`
5. Cut openings in walls using `door_positions` and `wall_solids`
6. Calibrate assembled drawing to produce `metric_mosaic`
7. Publish final model when all structural elements are confirmed

## Retrieved Lessons
- **Wall/room dependency chain**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (validated in R10/R14)
- **Metric calibration**: Requires `assembled_plan` for `calibrate_mosaic` (R06)
- **Floor slab dependency**: Needs `room_boundaries` from starting stock (R18)
- **Publication requirements**: All structural elements (`floor_slabs`, `walls_with_openings`) must be present (R18)

## Execution Checklist
1. **Verify prerequisites**: 
   - Confirm `assembled_plan` and `door_positions` are in starting stock
   - Check `room_boundaries` and `wall_network` availability

2. **Build floor slabs**: 
   - Execute `build_floor_slabs` using `room_boundaries` from starting stock
   - Verify `floor_slabs` in available_outputs

3. **Extrude walls**: 
   - Run `extrude_walls` with `wall_footprints` from starting stock
   - Confirm `wall_solids` in available_outputs

4. **Resolve door positions**: 
   - Call `resolve_door_positions` using `wall_network` and `room_boundaries`
   - Verify `door_positions` (already in starting stock) and `wall_network` availability

5. **Cut openings**: 
   - Execute `cut_openings` with `wall_solids` and `door_positions`
   - Confirm `walls_with_openings` in available_outputs

6. **Calibrate mosaic**: 
   - Run `calibrate_mosaic` using `assembled_plan` from starting stock
   - Verify `metric_mosaic` in available_outputs

7. **Publish model**: 
   - Use `publish` when all required outputs (`floor_slabs`, `walls_with_openings`, `metric_mosaic`) are confirmed
   - Ensure remaining work units (12) are sufficient for final steps

## Cautions
- **Work unit conservation**: Prioritize steps with higher resource requirements (e.g., `extrude_walls` consumes 1 work unit)
- **Dependency order**: Cannot omit `extrude_walls` before `cut_openings` or `resolve_door_positions` before `cut_openings`
- **Calibration dependency**: `calibrate_mosaic` requires `assembled_plan` from starting stock
- **Submission requirement**: `publish` only when all structural elements (`floor_slabs`, `walls_with_openings`) are confirmed
- **Inventory validation**: Always check `available_outputs` before executing new steps to avoid invalid_action_format receipts

Current observations and environment feedback always override this skill.