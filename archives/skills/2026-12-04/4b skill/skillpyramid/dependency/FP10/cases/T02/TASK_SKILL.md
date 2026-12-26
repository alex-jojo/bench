# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates using existing wall axes, network data, and assembled plan fragments.

## Possible Strategies
1. Use `resolve_door_positions` tool to generate door positions from wall axes and plan data
2. Verify output matches required format and coordinate system
3. Submit final door positions via `publish` when all prerequisites are met

## Retrieved Lessons
- **dependency-fp10-r01**: Confirm that `resolve_door_positions` is the correct final step after preparing wall axes, split intersections, and welded endpoints
- **dependency-fp10-r14**: Ensure metric coordination between assembled plan and wall network
- **dependency-fp10-r03**: Verify that wall axes are properly split and network is fully connected before positioning

## Execution Checklist
1. Confirm `wall_axes` and `wall_network` are fully connected and validated
2. Run `resolve_door_positions` to generate `door_positions` output
3. Verify `door_positions` matches required format and coordinate system
4. Use `publish` to submit final door positions when all artifacts are in confirmed inventory

## Cautions
- Ensure wall axes are properly split (via `split_intersections`) and network is fully connected before positioning
- Do not repeat completed processing (e.g., `resolve_door_positions` after output is already generated)
- Verify `door_positions` is the only required output before submitting
- Current observations and environment feedback always override this skill