# Wall Model with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Model-assembly task to deliver walls_with_openings by processing wall axes, extruding into solids, and cutting openings using calibrated metrics from the assembled plan.

## Possible Strategies
1. Verify wall_axes and split_axes are available for endpoint welding
2. Generate wall_network through endpoint welding
3. Build wall_footprints for extrusion
4. Extrude into full-height wall_solids
5. Resolve door positions using calibrated metrics
6. Cut openings in wall_solids
7. Confirm walls_with_openings in inventory for publication

## Retrieved Lessons
- **dependency-fp07-r16** confirms that resolving door positions before cutting is critical for accurate openings
- **model-assembly-coordination** emphasizes sequential processing of axes → network → extrusion → cutting
- **dependency-fp07-r06** validates the necessity of wall_network creation through welding endpoints

## Execution Checklist
1. **Verify wall_axes and split_axes** are in inventory (from starting_stock). If missing, inspect to confirm availability.
2. **Run weld_endpoints** to join wall axes into a connected wall network (produces wall_network).
3. **Run build_wall_footprints** to create structural foundations for extrusion (produces wall_footprints).
4. **Run extrude_walls** to generate full-height wall_solids from footprints (produces wall_solids).
5. **Run resolve_door_positions** using assembled_plan and calibrated metrics (east_metric/west_metric) to locate openings (produces door_positions).
6. **Run cut_openings** to modify wall_solids with door_positions (produces walls_with_openings).
7. **Inspect inventory** to confirm presence of walls_with_openings, door_positions, and wall_solids.
8. **Run publish** only when all required deliverables are confirmed in available_outputs.

## Cautions
- Never reprocess completed operations (e.g., re-running weld_endpoints if wall_network already exists)
- Ensure calibration metrics (east_metric/west_metric) are available before resolving door positions
- Verify inventory completeness at each step to avoid voiding the candidate
- Avoid assuming wall_solids are pre-existing; extrude_walls must be explicitly executed

Current observations and environment feedback always override this skill.