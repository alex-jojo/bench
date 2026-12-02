# Door Position Resolution via Wall Network Integration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using an existing wall network, ensuring alignment with fragmented plan data.

## Possible Strategies
1. Verify wall_network and split_axes are available from starting_stock
2. Execute resolve_door_positions to generate door_positions
3. Confirm output is in inventory before submission

## Retrieved Lessons
- Use wall_network as input for resolve_door_positions (dependency-fp02-r01)
- Ensure split_axes is available for geometric alignment (sequential-floor-plan-assembly)
- Directly generate door_positions when wall_network is validated (dependency-fp02-r06)

## Execution Checklist
1. **Inspect Inventory**: Confirm wall_network and split_axes are available  
   - Use `inspect` to verify starting_stock contains required inputs
2. **Resolve Door Positions**: Execute `resolve_door_positions` with wall_network  
   - This produces the required `door_positions` output
3. **Final Inspection**: Verify door_positions is in confirmed inventory  
   - Use `inspect` to ensure output is available before submission
4. **Submit Deliverable**: Use `publish` when all requirements are met

## Cautions
- Cannot repeat completed processing (wall_network is already in stock)
- Requires split_axes for proper geometric alignment
- Ensure no missing inputs before executing resolve_door_positions
- Submission fails if door_positions is not in inventory

Current observations and environment feedback always override this skill.