# Door Position Resolution from Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using an existing wall network and assembled plan, avoiding redundant processing of fragmented sheets.

## Possible Strategies
1. Verify wall_network and assembled_plan availability via inspection
2. Execute resolve_door_positions to calculate door placements
3. Publish door_positions as the final deliverable

## Retrieved Lessons
- wall-network-calibration-and-construction: Wall network provides geometric foundation for coordinate alignment
- dependency-fp09-r01: Assembled_plan and wall_network are prerequisites for door resolution
- dependency-fp09-r07: resolve_door_positions must execute after complete wall network construction

## Execution Checklist
- [ ] Inspect inventory to confirm wall_network and assembled_plan are present
- [ ] Execute `resolve_door_positions` using available wall_network and assembled_plan
- [ ] Verify door_positions is generated in inventory
- [ ] Use `publish` to export door_positions when all required outputs are confirmed

## Cautions
- Requires complete wall_network construction; missing inputs will block resolution
- Cannot be applied to non-fragmented or uncalibrated plans
- Ensure remaining_calls > 0 before submission to avoid premature termination

Current observations and environment feedback always override this skill.