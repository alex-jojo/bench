# Extrude and Cut Wall Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by extruding wall networks into full-height solids and cutting scheduled openings, using the available wall_network and resolving door positions.

## Possible Strategies
1. Use the atomic sequence of extruding walls, resolving door positions, and cutting openings to produce the required output.
2. Ensure all prerequisites (wall_network, door_positions) are available before initiating the sequence.
3. Verify the final output exists in the inventory before submission.

## Retrieved Lessons
- **extrude-walls-cut-openings-sequence**: Provides the core sequence of extruding walls and cutting openings.
- **dependency-fp02-r01**: Highlights the need to resolve door positions before cutting openings.
- **dependency-fp02-r06**: Emphasizes the importance of `wall_network` as a prerequisite for extrusion.

## Execution Checklist
1. **Inspect** to confirm `wall_network` is in the inventory (available in starting_stock).
2. **Run `extrude_walls`** to generate `wall_solids` from `wall_network`.
3. **Run `resolve_door_positions`** to determine scheduled opening coordinates (requires `wall_network` or `wall_solids` as input).
4. **Run `cut_openings`** with `wall_solids` and `door_positions` to produce `walls_with_openings`.
5. **Verify** `walls_with_openings` is in the inventory.
6. **Use `publish`** to submit the deliverable once all prerequisites are met.

## Cautions
- Avoid reprocessing completed steps (e.g., `extrude_walls` if `wall_solids` already exists).
- Ensure sufficient work units (12 available) for all operations.
- Verify `door_positions` are resolved before `cut_openings` to ensure accurate openings.
- Check remaining calls (14 available) to ensure sequence completion without exceeding limits.

Current observations and environment feedback always override this skill.