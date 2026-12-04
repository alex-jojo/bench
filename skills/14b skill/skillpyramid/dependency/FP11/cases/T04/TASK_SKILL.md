# Wall Opening Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construction-delivery of walls_with_openings by executing a sequence of wall extrusion, door positioning, and opening cut operations.

## Possible Strategies
1. Generate room boundaries from wall network topology
2. Extrude walls into full-height solids using processed axes
3. Resolve door positions based on assembled plan and room boundaries
4. Cut scheduled openings in wall solids

## Retrieved Lessons
- **generate-room-boundaries**: Network topology validation for wall integrity requires split_axes, wall_axes, and assembled_plan to produce room_boundaries
- **dependency-fp11-r04**: Extrusion and cutting workflow requires extrude_walls (wall_axes input) followed by resolve_door_positions (requires room_boundaries) and cut_openings
- **dependency-fp11-r16**: Door position resolution is prerequisite for opening cuts and requires room boundaries

## Execution Checklist
1. Confirm assembled_plan, split_axes, and wall_axes are available in inventory
2. [reuse skill: generate-room-boundaries] to produce room_boundaries from wall network topology
3. Use extrude_walls with wall_axes to generate wall_solids
4. Use resolve_door_positions with assembled_plan and room_boundaries to locate openings
5. Execute cut_openings with wall_solids and door_positions to produce walls_with_openings
6. Verify walls_with_openings is present in confirmed inventory
7. Use publish to submit deliverable when all required outputs are confirmed

## Cautions
- Ensure wall_solids generation precedes opening cuts
- Verify door_positions resolution completes before cutting
- Confirm metric calibration completeness from east/west sheets
- Do not attempt cut_openings without valid wall_solids and door_positions
- Room boundaries must be generated before resolve_door_positions

Current observations and environment feedback always override this skill.