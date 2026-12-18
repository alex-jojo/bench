# Resolve Door Positions from Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates using an existing wall network and assembled plan, ensuring alignment with calibrated fragments.

## Possible Strategies
1. Verify wall_network and assembled_plan are available in the inventory
2. Execute resolve_door_positions tool with assembled_plan and wall_network inputs
3. Confirm door_positions is generated before final publication

## Retrieved Lessons
- **Wall Network Prerequisite**: The resolve_door_positions tool requires wall_network (from weld_endpoints and split_intersections) as confirmed by dependency-fp01-r01 and R16 trajectories
- **Coordinate Alignment**: Requires assembled_plan for spatial referencing, as shown in hierarchical-model-completion-workflow
- **Critical Dependency**: Missing wall_network invalidates door position calculation (as seen in dependency-fp01-r13 failure case)

## Execution Checklist
- [ ] Inspect inventory to confirm wall_network and assembled_plan are present
- [ ] Execute `resolve_door_positions` with assembled_plan and wall_network inputs
- [ ] Verify door_positions is in the confirmed inventory
- [ ] Use `publish` when door_positions is available and all required outputs are complete

## Cautions
- Assumes wall_network is fully formed and calibrated
- Requires assembled_plan for spatial reference
- Missing wall_network or assembled_plan will prevent successful execution
- Do not reuse resolve_door_positions if wall_network is incomplete

Current observations and environment feedback always override this skill.