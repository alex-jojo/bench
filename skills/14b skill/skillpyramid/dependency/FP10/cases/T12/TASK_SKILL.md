# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete floor-plan model (`complete_model`) by combining room floors and walls with scheduled door openings, leveraging existing wall network and room boundary data.

## Possible Strategies
1. Verify floor slabs are generated from room boundaries
2. Generate full-height wall solids from wall footprints
3. Cut openings in walls using resolved door positions
4. Confirm all required components are present
5. Submit final model via `publish`

## Retrieved Lessons
- **wall-network-and-door-position-preparation** establishes prerequisite wall network and door position data
- **dependency-fp10-r17** demonstrates integrating wall openings with existing network preparation
- **dependency-fp10-r20** shows model assembly with reused wall network components

## Execution Checklist
1. **Inspect inventory** to confirm `floor_slabs` exists (generated via `build_floor_slabs` if missing)
2. **Extrude walls** (`extrude_walls`) to generate `wall_solids` from `wall_footprints` (already in starting_stock)
3. **Cut openings** (`cut_openings`) in `wall_solids` using `door_positions` (already in starting_stock)
4. **Verify inventory** contains `floor_slabs`, `walls_with_openings`, and all starting_stock artifacts
5. **Publish** (`publish`) only when all required outputs are confirmed

## Cautions
- Ensure `extrude_walls` precedes `cut_openings` (single-use operations cannot be reordered)
- Avoid reprocessing completed operations (repeats void the candidate)
- Confirm `door_positions` align with `room_boundaries` before cutting openings
- `publish` is only valid when all required outputs are in confirmed inventory

Current observations and environment feedback always override this skill.