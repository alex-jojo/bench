# Cut Openings for Walls

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls_with_openings by sequentially processing wall solids and scheduled openings, ensuring all required artifacts are confirmed in the inventory.

## Possible Strategies
1. Generate full-height wall solids using `extrude_walls`.
2. Locate scheduled openings in model coordinates using `resolve_door_positions`.
3. Cut openings in wall solids using `cut_openings`.
4. Publish the final deliverable once all required outputs are confirmed.

## Retrieved Lessons
- **dependency-fp01-r05**: Sequential wall processing for openings requires `extrude_walls` → `resolve_door_positions` → `cut_openings`.
- **building-floor-plan-model**: Tool ordering for floor plan assembly ensures dependencies are met.

## Execution Checklist
1. **Check inventory**: Confirm `wall_solids` is available. If not:
   - Call `extrude_walls` to generate `wall_solids`.
2. **Check inventory**: Confirm `door_positions` is available. If not:
   - Call `resolve_door_positions` to locate openings.
3. **Call `cut_openings`**: Use `wall_solids` and `door_positions` to produce `walls_with_openings`.
4. **Publish**: Only call `publish` when `walls_with_openings` is confirmed in the inventory.

## Cautions
- Avoid repeating completed processing (e.g., reusing `extrude_walls` after `wall_solids` is already in inventory).
- Ensure `wall_solids` is available before cutting openings.
- Use remaining work units and calls efficiently to avoid exceeding limits.
- If `cut_openings` fails (e.g., due to missing inputs), recheck `wall_solids` and `door_positions` before retrying.

Current observations and environment feedback always override this skill.