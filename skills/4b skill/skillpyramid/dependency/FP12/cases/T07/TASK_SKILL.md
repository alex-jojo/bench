# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding walls, resolving door positions, and cutting scheduled openings.

## Possible Strategies
1. **Extrude walls** to create wall_solids if not already available.
2. **Resolve door positions** to determine opening locations if not already available.
3. **Cut openings** in the wall_solids using the resolved door positions.

## Retrieved Lessons
- **Extrude walls** is required to generate wall_solids, which are needed for cutting openings (dependency-fp12-r16).
- **Resolve door positions** is necessary to locate scheduled openings in model coordinates (dependency-fp12-r16).
- **Cut openings** directly produces the required output `walls_with_openings` (cut_openings tool).

## Execution Checklist
1. **Check inventory** for `wall_solids`. If missing:
   - Run `extrude_walls` to generate `wall_solids`.
2. **Check inventory** for `door_positions`. If missing:
   - Run `resolve_door_positions` to generate `door_positions`.
3. **Run `cut_openings`** using `wall_solids` and `door_positions` to produce `walls_with_openings`.
4. **Publish** the final output when all required artifacts are confirmed.

## Cautions
- Ensure `wall_solids` are available before cutting openings.
- Do not skip `resolve_door_positions` if door positions are needed for accurate cutting.
- Single-use processing: Repeating tools after execution voids the candidate.
- Verify all required outputs (`walls_with_openings`, `door_positions`) are in the confirmed inventory before publishing.