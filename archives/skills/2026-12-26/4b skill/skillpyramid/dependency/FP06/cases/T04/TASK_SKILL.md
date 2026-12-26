# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To cut scheduled openings in walls to produce the required output `walls_with_openings` using the available tools and starting stock.

## Possible Strategies
1. **Extrude Walls**: Generate full-height wall solids using `extrude_walls`.
2. **Resolve Door Positions**: Locate scheduled openings in model coordinates using `resolve_door_positions`.
3. **Cut Openings**: Use `cut_openings` to create walls with openings.

## Retrieved Lessons
- **Extrude Walls First**: `extrude_walls` must be executed before `cut_openings` to generate `wall_solids`.
- **Resolve Door Positions**: `resolve_door_positions` is required to provide `door_positions` for `cut_openings`.
- **Sequential Processing**: Tools must be applied in the correct order to ensure dependencies are met.

## Execution Checklist
1. **Check for `wall_solids`**:
   - If `wall_solids` is not in the inventory, execute `extrude_walls`.
2. **Check for `door_positions`**:
   - If `door_positions` is not in the inventory, execute `resolve_door_positions`.
3. **Execute `cut_openings`**:
   - Once `wall_solids` and `door_positions` are confirmed, call `cut_openings` to produce `walls_with_openings`.
4. **Publish**:
   - After `walls_with_openings` is in the inventory, use `publish` to submit the deliverable.

## Cautions
- **Resource Management**: Ensure work units and calls are tracked to avoid exceeding limits.
- **Dependency Checks**: Do not skip steps that are prerequisites for `cut_openings`.
- **Inventory Verification**: Confirm all required outputs are present before publishing.
- **Single-Use Tools**: Do not reuse completed processing steps as it voids the candidate.

Current observations and environment feedback always override this skill.