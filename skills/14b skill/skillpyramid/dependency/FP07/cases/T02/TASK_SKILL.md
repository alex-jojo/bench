# Door Position Resolution in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates for a floor plan using pre-assembled plan data and existing wall network components.

## Possible Strategies
Leverage pre-processed wall networks and split axes from the assembled plan to directly resolve door positions without reprocessing completed operations.

## Retrieved Lessons
- **model-assembly-coordination**: Coordinates interdependent model components with inventory verification
- **dependency-fp07-r03**: Door position resolution workflow using assembled plan data
- **dependency-fp07-r06**: Wall model construction workflow with coordinate-based outputs

## Execution Checklist
1. Confirm wall_network and split_axes are present in starting_stock (already available)
2. Execute resolve_door_positions to generate door_positions (target output)
3. Verify door_positions is explicitly listed in available_outputs
4. Use publish only when door_positions is confirmed in inventory

## Cautions
- Do not reprocess completed operations like split_intersections or weld_endpoints
- Ensure wall_network is valid before resolving door positions
- Avoid redundant calibration steps as east_metric/west_metric are already in starting_stock

Current observations and environment feedback always override this skill.