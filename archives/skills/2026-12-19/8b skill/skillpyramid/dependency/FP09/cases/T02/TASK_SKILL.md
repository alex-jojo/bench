# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using an existing wall network, enabling submission of the required deliverable.

## Possible Strategies
1. Confirm wall_network is available in inventory (already present in starting_stock)
2. Execute resolve_door_positions to generate door_positions
3. Verify door_positions meets deliverable requirements
4. Submit the completed output

## Retrieved Lessons
- **dependency-fp09-r12**: Requires wall_network for accurate door position calculation
- **wall-network-dependency-workflow**: Confirms sequential processing of axes and endpoints as prerequisite
- **dependency-fp09-r07**: Highlights wall solids/openings as alternative dependencies but not required here

## Execution Checklist
- **Confirm inventory contains wall_network** (already in starting_stock)
- **Execute resolve_door_positions** (requires wall_network as input)
- **Verify door_positions is generated** (check available_outputs after processing)
- **Submit via publish** when door_positions is confirmed in inventory

## Cautions
- Ensure wall_network is properly aligned with coordinate system
- Avoid redundant processing of already available outputs
- Monitor work units (1 unit consumed by resolve_door_positions, 0 by publish)
- Success depends on valid wall_network input (not just presence)

Current observations and environment feedback always override this skill.