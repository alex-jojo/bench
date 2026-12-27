# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a standardized workflow to generate walls_with_openings by aligning wall solids with scheduled door openings.

## Possible Strategies
1. Use existing wall_network to generate wall_solids via extrude_walls.
2. Resolve door positions using wall_axes and split_axes.
3. Cut openings in wall_solids to produce walls_with_openings.
4. Publish the final deliverable once all artifacts are confirmed.

## Retrieved Lessons
- **Extrude Walls**: Generate full-height wall solids from wall_network (dependency-fp03-r11).
- **Resolve Door Positions**: Align door openings with wall axes (resolve-door-positions).
- **Cut Openings**: Apply door_positions to wall_solids to create walls_with_openings (dependency-fp03-r17).

## Execution Checklist
1. **Verify Inputs**: Confirm wall_axes and split_axes are available in the inventory (starting_stock includes these).
2. **Generate Wall Solids**: If wall_solids are not present, execute `extrude_walls` to create them.
3. **Resolve Door Positions**: Apply `resolve-door-positions` to generate door_positions.
4. **Cut Openings**: Use `cut_openings` with wall_solids and door_positions to produce walls_with_openings.
5. **Publish**: Execute `publish` only when walls_with_openings are confirmed in the inventory.

## Cautions
- Ensure wall_solids and door_positions are available before cutting; missing inputs void the process.
- Avoid repeating completed operations (e.g., extrude_walls after wall_solids are already produced).
- If `cut_openings` fails, recheck door_positions and wall_solids for alignment.
- Use `inspect` to confirm all required outputs (walls_with_openings) are in the confirmed inventory before publishing.

Current observations and environment feedback always override this skill.