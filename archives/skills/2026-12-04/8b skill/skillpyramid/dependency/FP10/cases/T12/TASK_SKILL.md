# Complete Floor-Wall Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model with room floors, full-height walls, and scheduled door openings using modular processing steps.

## Possible Strategies
1. Build room floor slabs from room boundaries
2. Extrude wall footprints to create wall solids
3. Resolve door positions using wall network and split axes
4. Cut openings in walls using resolved door positions
5. Validate all required outputs before final publication

## Retrieved Lessons
- **floor-plan-construction-workflow**: Requires sequential processing from wall network to structural bases to openings
- **dependency-fp10-r04**: Floor slabs are mandatory precondition for model completion
- **dependency-fp10-r17**: Cutting openings must follow door position resolution
- **dependency-fp10-r01**: Door positioning requires wall network and split axes

## Execution Checklist
- **Confirm floor slabs**: If `floor_slabs` not in inventory, execute `build_floor_slabs` using `room_boundaries` (already in starting_stock)
- **Generate wall solids**: Execute `extrude_walls` with `wall_footprints` (from starting_stock) to produce `wall_solids`
- **Resolve door positions**: Execute `resolve_door_positions` using `wall_network` (from starting_stock) and `split_axes` (from starting_stock)
- **Cut door openings**: Execute `cut_openings` with `wall_solids` (new output) and `door_positions` (from starting_stock)
- **Validate completeness**: Confirm inventory contains `floor_slabs`, `wall_solids`, `walls_with_openings`, and `room_boundaries`
- **Final publication**: Execute `publish` when all required outputs are confirmed

## Cautions
- Do not skip `build_floor_slabs` even if `floor_slabs` appears in starting_stock (R04 shows it's a mandatory precondition)
- Ensure `resolve_door_positions` occurs before `cut_openings` (R17 shows this sequence is required)
- Verify `wall_network` and `split_axes` are present before door position resolution (R01 establishes this dependency)
- Monitor work unit consumption: 4 units required for core operations (build_floor_slabs, extrude_walls, resolve_door_positions, cut_openings)

Current observations and environment feedback always override this skill.