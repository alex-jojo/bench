# Assemble Complete Model with Door Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with resolved door openings using existing construction outputs and required processing steps.

## Possible Strategies
1. Verify existing outputs in starting_stock: assembled_plan, door_positions, wall_network, room_boundaries, wall_footprints, split_axes
2. Extrude wall footprints to create full-height wall solids (wall_solids)
3. Cut openings in walls using existing door_positions to produce walls_with_openings
4. Build room floor slabs (floor_slabs)
5. Confirm all required outputs are available before publishing

## Retrieved Lessons
- **Extrusion Dependency**: Wall solids must be generated before cutting openings (dependency-fp12-r09)
- **Door Position Integration**: Existing door_positions from starting_stock eliminate need for separate resolution (dependency-fp12-r18)
- **Final Verification**: Publish requires floor_slabs, walls_with_openings, and assembled_plan (dependency-fp12-r20)

## Execution Checklist
- **Check Inventory**: Confirm wall_footprints and door_positions are present (starting_stock)
- **Extrude Walls**: Execute `extrude_walls` to produce `wall_solids` if missing
- **Cut Openings**: Run `cut_openings` with existing `door_positions` to generate `walls_with_openings`
- **Build Floors**: Use `build_floor_slabs` to create `floor_slabs`
- **Final Verification**: Ensure `floor_slabs`, `walls_with_openings`, and `assembled_plan` are in inventory
- **Publish**: Execute `publish` when all required outputs are confirmed

## Cautions
- Avoid redundant processing of existing outputs (e.g., don't re-extrude walls if wall_solids are already present)
- Verify door_positions are correctly aligned with wall_solids before cutting openings
- Monitor work units (12 available) and remaining calls (14) to optimize operation order
- Ensure all required outputs are in inventory before submission to prevent workflow voidance