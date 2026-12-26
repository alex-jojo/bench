# Door Position Resolution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using pre-existing wall network and axis data to fulfill the target deliverable.

## Possible Strategies
1. Confirm wall_network and split_axes are available from starting stock
2. Execute resolve_door_positions to generate door_positions
3. Verify door_positions meets quality standards
4. Publish the final deliverable

## Retrieved Lessons
- From dependency-fp07-r12: resolve_door_positions requires wall_network and room_boundaries, but room_boundaries are not in starting stock
- From dependency-fp07-r07: resolve_door_positions requires wall_axes and calibrated sheets (east_metric, west_metric) which are available
- From sequential-processing-complete-model-assembly: resolve_door_positions must precede cut_openings and requires wall_network

## Execution Checklist
- [ ] Inspect available_outputs to confirm wall_network and split_axes are present
- [ ] Execute resolve_door_positions (requires wall_network and split_axes)
- [ ] Verify door_positions is in confirmed inventory
- [ ] Use publish tool when door_positions is available

## Cautions
- Requires wall_network and split_axes to be available; missing inputs will block processing
- Ensure no prior attempts to resolve door_positions have been made (single-use rule)
- Verify all required outputs are present before submission

Current observations and environment feedback always override this skill.