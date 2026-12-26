# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structural-modeling task to deliver a complete floor-plan model with room floors and walls containing scheduled door openings.

## Possible Strategies
1. Verify prerequisite outputs (assembled_plan, door_positions) are available from starting_stock.
2. Build room floor slabs from room_boundaries using build_floor_slabs.
3. Generate wall_solids via extrude_walls (using wall_footprints from starting_stock).
4. Cut openings in wall_solids using cut_openings with door_positions to produce walls_with_openings.
5. Confirm all components (floor_slabs, walls_with_openings, room_boundaries) are present for final submission via publish.

## Retrieved Lessons
- **dependency-fp09-r08**: Assembled plan validation workflow confirms wall_network and door_positions are prerequisites for structural components.
- **model-assembly-structural-workflow**: Structural dependencies require extrude_walls before cut_openings, and floor_slabs must precede wall operations.
- **dependency-fp09-r16**: Metric calibration verification ensures door_positions are aligned with wall_network before cutting openings.

## Execution Checklist
1. **Inventory Check**: Confirm assembled_plan, door_positions, room_boundaries, wall_footprints are in starting_stock.
2. **Floor Slabs**: If floor_slabs not in inventory, execute `build_floor_slabs` using room_boundaries.
3. **Wall Solids**: If wall_solids not in inventory, execute `extrude_walls` using wall_footprints.
4. **Openings**: Execute `cut_openings` using wall_solids and door_positions to produce walls_with_openings.
5. **Final Validation**: Ensure floor_slabs, walls_with_openings, and room_boundaries are all confirmed in inventory.
6. **Publish**: Use `publish` only when all required artifacts are present.

## Cautions
- Avoid reprocessing completed operations (check episode_completed_operations).
- Ensure door_positions are correctly aligned with wall_network before cutting openings.
- Maintain work unit budget (12 units available; each processing step costs 1 unit).
- Do not submit without walls_with_openings and floor_slabs in inventory.

Current observations and environment feedback always override this skill.