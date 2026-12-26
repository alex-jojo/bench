# Complete Floor and Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with floors, walls, and scheduled door openings using existing components and required processing steps.

## Possible Strategies
1. Use existing room boundaries and wall network to build floors.
2. Generate full-height walls from footprints.
3. Apply door openings to walls using pre-located positions.
4. Combine all elements into the final model via publication.

## Retrieved Lessons
- **building-floor-plan-model**: Sequential processing of tools to generate required outputs.
- **dependency-fp01-r05**: Critical sequence for integrating door openings into walls.
- **dependency-fp01-r02**: Floor slabs depend on room boundaries and wall network.

## Execution Checklist
1. **Confirm availability**: Ensure `room_boundaries` and `wall_network` are in inventory (already present in starting stock).
2. **Build floor slabs**: Call `build_floor_slabs` using `room_boundaries` to generate `floor_slabs`.
3. **Extrude walls**: Use `wall_footprints` (from starting stock) with `extrude_walls` to create `wall_solids`.
4. **Resolve door positions**: Call `resolve_door_positions` to ensure door openings are correctly placed (pre-located in starting stock).
5. **Cut openings**: Apply `cut_openings` to `wall_solids` using `door_positions` to produce `walls_with_openings`.
6. **Publish**: Call `publish` only when `floor_slabs`, `walls_with_openings`, and `assembled_plan` are confirmed in inventory.

## Cautions
- Avoid reprocessing already completed steps (e.g., `extrude_walls` after `wall_solids` is already in inventory).
- Ensure `door_positions` are correctly applied to walls before final assembly.
- Verify all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are present before publishing.
- Do not skip `cut_openings` as it is critical for incorporating scheduled door openings.