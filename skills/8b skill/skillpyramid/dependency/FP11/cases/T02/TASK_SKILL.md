# Resolve Door Positions from Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates using pre-existing wall network and calibration data.

## Possible Strategies
1. Verify wall_network and split_axes are available from starting stock
2. Confirm calibration metrics (east_metric, west_metric) are present
3. Execute resolve_door_positions to calculate door positions
4. Publish the final deliverable once door_positions is confirmed

## Retrieved Lessons
- **Wall Network Dependency**: `resolve_door_positions` requires `wall_network` (dependency-fp11-r12)
- **Axis Extraction**: `split_intersections` must precede `weld_endpoints` to create valid wall network (dependency-fp11-r06)
- **Calibration Necessity**: `east_metric` and `west_metric` are required for coordinate alignment (dependency-fp11-r03)
- **Failure Prevention**: Missing inputs will block resolution (dependency-fp11-r15)

## Execution Checklist
1. **Verify Inputs**: Confirm `wall_network` and `split_axes` are in available_outputs
2. **Check Calibration**: Ensure `east_metric` and `west_metric` are present
3. **Resolve Positions**: Execute `resolve_door_positions` when all prerequisites are met
4. **Final Validation**: Inspect to confirm `door_positions` is generated
5. **Submit Output**: Use `publish` when `door_positions` is in inventory

## Cautions
- Requires proper calibration metrics; missing inputs will block resolution
- Do not execute if `wall_network` is incomplete
- Verify `split_axes` is available before proceeding
- Ensure no prior `door_positions` exists in inventory
- Monitor work units (12 available) for processing costs

Current observations and environment feedback always override this skill.