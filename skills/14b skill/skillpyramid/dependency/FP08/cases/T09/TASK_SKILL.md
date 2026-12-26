# Floor-Plan Model Completion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete building model with walls and floors, reusing foundational wall network and room boundary generation

## Possible Strategies
1. Reuse pre-existing wall network and room boundaries from assembled_plan
2. Extrude walls to full height before cutting openings
3. Resolve door positions before cutting wall openings
4. Build floor slabs using room boundaries
5. Verify complete_model requirements before submission

## Retrieved Lessons
- Reuse wall-network-and-room-boundary-generation when wall_axes and split_axes are available (dependency-fp08-r05)
- Extrude walls before cutting openings to ensure wall_solids availability (dependency-fp08-r16)
- Confirm metric_mosaic calibration before final submission (dependency-fp08-r20)

## Execution Checklist
1. Confirm assembled_plan and metric_mosaic are in starting_stock
2. Reuse wall-network-and-room-boundary-generation to generate wall_network and room_boundaries
3. Execute extrude_walls to generate wall_solids
4. Resolve door positions using resolve_door_positions
5. Cut openings in wall_solids with cut_openings to produce walls_with_openings
6. Build floor slabs using build_floor_slabs with room_boundaries
7. Verify presence of both floor_slabs and walls_with_openings in inventory
8. Use publish only when all required outputs are confirmed

## Cautions
- Avoid recalibrating already-processed fragments (metric_mosaic is pre-calibrated)
- Verify door_positions precede cut_openings to ensure proper alignment
- Confirm wall_solids existence before invoking cut_openings
- Do not repeat processing steps that have already been completed
- Ensure room_boundaries are available before building floor slabs

Current observations and environment feedback always override this skill.