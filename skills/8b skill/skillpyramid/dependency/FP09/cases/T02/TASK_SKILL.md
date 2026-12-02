# Door Position Resolution from Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions using existing wall network and calibration data when direct measurement is not feasible.

## Possible Strategies
1. Verify wall_network and split_axes are available for geometric analysis.
2. Use the resolve_door_positions tool to calculate door positions based on wall network topology.
3. Ensure all prerequisites (calibrated sheets, assembled plan) are in place before execution.

## Retrieved Lessons
- **dependency-fp09-r12**: Integrate wall network with reusable workflow for door positioning.
- **dependency-fp09-r01**: Use sheet calibration and wall network construction for position resolution.
- **dependency-fp09-r09**: Sequential processing for complete model assembly including position data.

## Execution Checklist
- **Check wall_network availability**: Confirm `wall_network` is in `available_outputs`.
- **Execute resolve_door_positions**: Call `resolve_door_positions` to generate `door_positions`.
- **Verify output**: Ensure `door_positions` appears in `available_outputs`.
- **Publish deliverable**: Use `publish` when `door_positions` is confirmed and all calls are used.

## Cautions
- Requires proper calibration of east/west sheets for accurate positioning.
- Missing wall_network will prevent position calculation.
- Ensure no repeated processing of completed steps to avoid voiding the candidate.