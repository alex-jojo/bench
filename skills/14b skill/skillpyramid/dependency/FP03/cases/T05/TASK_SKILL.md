# Wall Model with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construction-modeling task to deliver walls_with_openings using existing plan axes and calibrated metrics.

## Possible Strategies
1. Derive wall network from existing axes and split axes
2. Extrude network into full-height wall solids
3. Cut openings using door position data
4. Verify all required outputs are available before submission

## Retrieved Lessons
- From dependency-fp03-r04: Cut openings requires wall_solids and door_positions as prerequisites
- From dependency-fp03-r16: Build wall footprints first if not in starting_stock
- From dependency-fp03-r09: Resolve door positions must precede cut_openings

## Execution Checklist
1. Confirm wall_axes and split_axes are available in starting_stock
2. Execute weld_endpoints to generate wall_network from axes
3. Execute extrude_walls to create wall_solids from wall_network
4. Execute resolve_door_positions to locate openings in model coordinates
5. Execute cut_openings using wall_solids and door_positions to produce walls_with_openings
6. Verify walls_with_openings is in available_outputs
7. Use publish tool when all required outputs are confirmed

## Cautions
- Avoid reprocessing already calibrated metrics (east_metric/west_metric)
- Ensure wall_network is fully connected before extrusion
- Verify resolve_door_positions is executed before cut_openings
- Do not repeat operations already in starting_stock (e.g., split_axes)

Current observations and environment feedback always override this skill.