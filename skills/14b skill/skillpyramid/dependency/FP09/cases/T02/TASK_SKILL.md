# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates from a pre-assembled floor plan with existing wall network data

## Possible Strategies
Leverage pre-assembled plan components to directly resolve door positions without recalibrating fragments or rebuilding wall networks

## Retrieved Lessons
- "model-assembly-structural-workflow" establishes that wall_network is prerequisite for door positioning
- "dependency-fp09-r15" confirms resolve_door_positions must be called after wall_network is confirmed
- "dependency-fp09-r01" shows assembled_plan enables direct door position resolution without recalibrating fragments

## Execution Checklist
1. Confirm wall_network is in inventory (already present in starting_stock)
2. Execute resolve_door_positions to generate door_positions
3. Verify door_positions appears in available_outputs
4. Use publish tool when door_positions is confirmed

## Cautions
- Do not attempt to rebuild wall_network - it's already confirmed in starting_stock
- Skip calibration steps as east_metric/west_metric are already available
- Avoid redundant processing of assembled_plan or split_axes
- Ensure resolve_door_positions is called before attempting submission

Current observations and environment feedback always override this skill.