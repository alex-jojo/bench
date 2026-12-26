# Cut Openings After Wall Extrusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To cut scheduled openings in wall solids after extruding walls from the wall network, producing walls_with_openings.

## Possible Strategies
1. **Extrude Walls**: Generate full-height wall solids from the existing wall network.
2. **Resolve Door Positions**: Locate scheduled openings using wall axes and network.
3. **Cut Openings**: Apply openings to wall solids to produce the final output.

## Retrieved Lessons
- **dependency-fp05-r09**: Sequential wall construction requires extrude_walls followed by resolve_door_positions and cut_openings.
- **dependency-fp05-r01**: Resolving door positions depends on wall axes and network.

## Execution Checklist
- **Check**: `wall_network` is available in starting stock.
- **Action**: `extrude_walls` (produces `wall_solids`).
- **Check**: `wall_axes` and `wall_network` are available.
- **Action**: `resolve_door_positions` (produces `door_positions`).
- **Check**: `wall_solids` and `door_positions` are confirmed.
- **Action**: `cut_openings` (produces `walls_with_openings`).
- **Check**: `walls_with_openings` is in `available_outputs`.
- **Action**: `publish` (ends the order).

## Cautions
- Do not re-extrude walls if `wall_solids` are already present.
- Ensure `door_positions` are resolved before cutting openings.
- Monitor work units to avoid exceeding the limit of 12.
- Avoid redundant processing of already completed steps.
- Always verify intermediate outputs are confirmed before proceeding.