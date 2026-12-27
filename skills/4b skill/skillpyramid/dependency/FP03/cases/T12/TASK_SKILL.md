# Complete Floor-Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble room floors and walls with scheduled door openings using starting_stock artifacts and required processing steps to produce the complete_model.

## Possible Strategies
1. Verify starting_stock completeness (assembled_plan, door_positions, wall_network, wall_axes, split_axes, wall_footprints, east_metric, west_metric).
2. Execute missing processing steps: build_floor_slabs, extrude_walls, cut_openings, and resolve_door_positions if needed.
3. Ensure door_positions are aligned with wall_axes before cutting openings.
4. Publish complete_model once all required artifacts are confirmed.

## Retrieved Lessons
- **dependency-fp03-r18**: Successful workflow includes resolving door positions, building walls, and publishing.
- **resolve-door-positions**: Critical for aligning door openings with wall axes.
- **dependency-fp03-r14**: Utilize starting_stock artifacts (assembled_plan, wall_network) to minimize redundant processing.

## Execution Checklist
1. **Verify starting_stock**: Confirm assembled_plan, door_positions, wall_network, wall_axes, split_axes, wall_footprints, east_metric, west_metric are available.
2. **Build floor slabs**: If floor_slabs not present, call `build_floor_slabs`.
3. **Extrude walls**: If wall_solids not present, call `extrude_walls`.
4. **Resolve door positions**: If wall_axes and split_axes are available, call `resolve_door_positions` to ensure door_positions are aligned.
5. **Cut openings**: If walls_with_openings not present, call `cut_openings` using door_positions and wall_solids.
6. **Publish**: Use `publish` only when all artifacts (floor_slabs, wall_solids, walls_with_openings, door_positions) are confirmed in the inventory.

## Cautions
- Avoid redundant processing of already completed steps (e.g., `extrude_walls` if wall_solids already exist).
- Ensure door_positions are properly aligned with wall_axes before cutting openings.
- If `resolve_door_positions` is missing, it must be executed to generate door_positions, even if they are in starting_stock.
- Always check inventory before executing new steps to prevent voiding the candidate.