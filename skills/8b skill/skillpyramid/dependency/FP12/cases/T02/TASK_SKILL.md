# Resolve Door Positions from Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` by resolving scheduled door openings using the existing wall network (`wall_network`) from the starting inventory.

## Possible Strategies
1. Directly use the available `wall_network` to execute `resolve_door_positions` and produce `door_positions`.
2. Verify `door_positions` is generated before final submission.

## Retrieved Lessons
- **resolve-door-positions**: Requires `wall_network` or `wall_solids` as input. Since `wall_network` is in starting_stock, it is valid input.
- **dependency-fp12-r14**: Emphasizes wall geometry resolution before door positioning. `wall_network` satisfies this requirement.
- **dependency-fp12-r01**: Demonstrates workflow using `wall_network` to derive door coordinates.

## Execution Checklist
1. **Confirm Input Availability**: Ensure `wall_network` is in `available_outputs` (starting_stock includes it).  
2. **Execute Tool**: Use `resolve_door_positions` with `wall_network` as input.  
3. **Verify Output**: Inspect to confirm `door_positions` appears in `available_outputs`.  
4. **Finalize**: Use `publish` to export `door_positions` once confirmed.

## Cautions
- **No Extrusion Needed**: Avoid unnecessary steps like `extrude_walls` since `wall_network` is already available.  
- **Single-Use Constraint**: `resolve_door_positions` cannot be reused after execution.  
- **Submission Dependency**: `publish` is valid only when `door_positions` is confirmed in inventory.  

Current observations and environment feedback always override this skill.