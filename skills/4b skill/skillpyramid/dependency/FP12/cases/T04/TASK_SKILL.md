# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform structural modification by cutting scheduled openings in wall solids after resolving door positions and generating wall solids.

## Possible Strategies
1. Resolve door positions using wall network and room boundaries.
2. Extrude walls into full-height solids.
3. Cut openings in the generated wall solids to produce the final output.

## Retrieved Lessons
- **resolve-door-positions**: Required to locate openings in model coordinates.
- **extrude-walls**: Needed to generate wall solids for cutting.
- **cut-openings**: Directly produces the required output `walls_with_openings`.

## Execution Checklist
1. **Check inventory**: Confirm `door_positions` is available. If missing:
   - Run `resolve_door_positions` using `wall_network` (from starting stock) and `room_boundaries` (generated via `trace_rooms`).
2. **Generate wall solids**:
   - Run `extrude_walls` to produce `wall_solids`.
3. **Cut openings**:
   - Run `cut_openings` on `wall_solids` to generate `walls_with_openings`.
4. **Publish**: Use `publish` only when `walls_with_openings` is confirmed in the inventory.

## Cautions
- Ensure `door_positions` is resolved before extruding walls.
- Avoid redundant processing of already completed steps (e.g., `extrude_walls` if `wall_solids` is already in inventory).
- Verify all required outputs (`door_positions`, `wall_solids`) are present before finalizing.

Current observations and environment feedback always override this skill.