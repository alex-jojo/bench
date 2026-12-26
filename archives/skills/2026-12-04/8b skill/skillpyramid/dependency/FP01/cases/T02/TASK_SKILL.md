# Resolve Door Positions from Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Derive door positions in model coordinates using pre-existing wall networks and split axes, ensuring alignment with architectural structure.

## Possible Strategies
1. Confirm availability of `split_axes` and `wall_network` from starting_stock
2. Execute `resolve_door_positions` to generate required output
3. Verify completion through inventory validation

## Retrieved Lessons
- **dependency-fp01-r16**: Requires splitting wall axes (`split_intersections`) and welding endpoints (`weld_endpoints`) before resolving door positions. These steps are assumed complete via `split_axes` and `wall_network` in starting_stock.
- **modularized-floor-plan-assembly-schema**: Emphasizes sequential processing of wall networks and axis splitting as foundational for door positioning.

## Execution Checklist
- **Confirm Inputs**: Use `inspect` to verify `split_axes` and `wall_network` are in inventory
- **Resolve Positions**: Execute `resolve_door_positions` (no inputs required beyond available artifacts)
- **Validate Output**: Use `inspect` to confirm `door_positions` is in inventory
- **Final Submission**: Use `publish` when all required outputs are confirmed

## Cautions
- Assumes `split_axes` and `wall_network` are complete and valid
- Requires exact tool naming from action_space (e.g., `resolve_door_positions`)
- No work units consumed for inspection or publication
- Final submission depends on complete inventory of required outputs

Current observations and environment feedback always override this skill.