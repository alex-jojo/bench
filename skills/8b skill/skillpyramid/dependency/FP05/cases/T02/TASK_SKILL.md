# Resolve Door Positions from Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using an existing wall network and calibration data, ensuring spatial accuracy for architectural deliverables.

## Possible Strategies
1. Verify wall_network is available in inventory (required prerequisite)
2. Execute `resolve_door_positions` to calculate door positions using the wall network
3. Publish final door_positions output when all requirements are met

## Retrieved Lessons
- **Wall Network Dependency**: From dependency-fp05-r11, wall_network must be fully resolved before door position calculation
- **Calibration Integration**: From dependency-fp05-r01, sheet calibration (east_metric/west_metric) enables accurate coordinate mapping
- **Sequential Processing**: From construct-wall-network, wall network construction requires axes extraction, intersection splitting, and endpoint welding

## Execution Checklist
- [ ] **Inspect Inventory**: Confirm `wall_network` is present in available_outputs
- [ ] **Resolve Door Positions**: Execute `resolve_door_positions` using existing `wall_network`
- [ ] **Publish Output**: Use `publish` tool when `door_positions` is available in inventory

## Cautions
- Requires complete `wall_network` as prerequisite; cannot reuse incomplete network construction
- Valid only when `east_metric` and `west_metric` calibration data are present in starting stock
- Fails if `wall_network` is missing or if `resolve_door_positions` cannot execute due to missing inputs

Current observations and environment feedback always override this skill.