# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using existing wall network data from the starting stock.

## Possible Strategies
1. Confirm wall_network availability from starting_stock
2. Execute door position resolution using resolve_door_positions
3. Publish final output once door_positions is confirmed

## Retrieved Lessons
- **floor-plan-model-assembly**: Wall network is critical for locating openings in model coordinates
- **dependency-fp05-r01**: Resolving door positions requires prior creation of wall_network
- **dependency-fp05-r16**: Sequential processing assumes wall network formation precedes door resolution

## Execution Checklist
- [ ] Inspect available_outputs to confirm wall_network is present
- [ ] Execute resolve_door_positions (requires wall_network as input)
- [ ] Verify door_positions is generated in available_outputs
- [ ] Use publish tool to export door_positions when all requirements are met

## Cautions
- Requires wall_network to be present in starting_stock
- Cannot repeat completed processing operations
- Ensure no missing dependencies before executing resolve_door_positions
- Submission requires door_positions to be in confirmed inventory

Current observations and environment feedback always override this skill.