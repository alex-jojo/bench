# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a floor-plan model with spatially coherent walls, rooms, and structural components by sequentially applying wall construction, door positioning, and floor slab generation using available outputs, followed by publication when all artifacts are confirmed.

## Possible Strategies
Leverage pre-existing wall network and door positions to generate walls with openings, then build floor slabs and wall footprints, finally assembling the model through calibrated fragments.

## Retrieved Lessons
- **dependency-fp05-r09**: Sequential assembly workflow (extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs)
- **sequence-based-floor-plan-assembly**: Procedural schema for wall preparation, room/door processing, and structural completion
- **dependency-fp05-r01**: Wall axes and network requirements for door positioning

## Execution Checklist
1. **Confirm wall_solids availability**: If not present, execute `extrude_walls` (requires wall_axes and wall_network from starting stock)
2. **Confirm walls_with_openings availability**: If not present, execute `cut_openings` (requires door_positions from starting stock)
3. **Confirm floor_slabs availability**: If not present, execute `build_floor_slabs` (requires wall_solids and room_boundaries from starting stock)
4. **Confirm all required artifacts**: Verify `floor_slabs`, `walls_with_openings`, and `door_positions` are in `available_outputs`
5. **Publish complete model**: Execute `publish` when all artifacts are confirmed in inventory

## Cautions
- Avoid repeating completed processing (e.g., `extrude_walls` already done if wall_solids are present)
- Ensure all inputs are available before proceeding (e.g., `wall_axes` and `wall_network` from starting stock)
- Monitor work units (12 available) and remaining calls (14) to avoid exceeding limits
- Do not skip calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) if `assembled_plan` is not already valid
- If `cut_openings` fails, recheck `door_positions` and wall network alignment
- Final `publish` is only valid when all required artifacts are confirmed in `available_outputs`