# Assemble Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete floor-plan model (`complete_model`) with room floors (`floor_slabs`) and walls with door openings (`walls_with_openings`), leveraging pre-existing wall network and room boundary data.

## Possible Strategies
1. Use pre-existing `wall_network` and `room_boundaries` from starting_stock
2. Generate `wall_solids` via extrusion if not already present
3. Cut openings using pre-existing `door_positions`
4. Build floor slabs using confirmed room boundaries
5. Submit via `publish` when all required components are confirmed

## Retrieved Lessons
- **dependency-fp03-r14** confirms the sequence: extrude walls → cut openings → build floor slabs
- **trace-rooms-for-room-boundaries** establishes that room boundaries must be generated from wall network before floor slabs
- **dependency-fp03-r16** validates that door positions can be used directly for opening cuts if already available

## Execution Checklist
1. Confirm `wall_network` and `room_boundaries` are present in starting_stock
2. If `wall_solids` not in inventory, execute `extrude_walls` using `wall_footprints` (available in starting_stock)
3. Execute `cut_openings` using `wall_solids` and pre-existing `door_positions` (from starting_stock)
4. Execute `build_floor_slabs` using `room_boundaries` (from starting_stock)
5. Verify presence of both `floor_slabs` and `walls_with_openings` in available_outputs
6. Use `publish` to submit the complete model

## Cautions
- Do not reprocess existing metrics (`east_metric`, `west_metric`, `assembled_plan`) already in starting_stock
- Ensure `wall_network` is valid before extruding walls
- Verify work_units (12 available) are sufficient for remaining operations
- Repeating `trace_rooms` on the same `wall_network` will void the candidate
- `publish` must only be used when both `floor_slabs` and `walls_with_openings` are confirmed

Current observations and environment feedback always override this skill.