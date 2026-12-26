# Room Floor Slab Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate room-specific floor slabs for enclosed spaces using existing wall networks and plan geometry, ensuring compliance with single-use processing constraints.

## Possible Strategies
Leverage pre-assembled wall network and plan geometry to:
1. Trace room boundaries using connected wall topology
2. Generate slabs using calibrated metrics
3. Submit via publish when floor_slabs are confirmed

## Retrieved Lessons
- floor-plan-model-assembly-composition: Sequential execution of room boundary identification and slab generation
- dependency-fp06-r07: Floor slab construction dependency with wall network reuse
- wall-axis-network-construction: Connected wall axis network as prerequisite

## Execution Checklist
1. Confirm wall_network is present in starting_stock (assembled_plan, metric_mosaic, wall_network)
2. If wall_footprints not in inventory, execute `build_wall_footprints`
3. Generate wall_solids via `extrude_walls`
4. Locate door positions using `resolve_door_positions`
5. Cut openings in wall_solids using `cut_openings`
6. Identify room boundaries with `trace_rooms`
7. Build floor slabs using `build_floor_slabs`
8. Verify both `floor_slabs` and `walls_with_openings` are in inventory
9. Execute `publish` to submit final deliverable

## Cautions
- Cannot repeat wall-axis-network-construction once completed (single-use processing)
- Must ensure room boundaries are explicitly defined before slab generation
- Verify metric calibration is complete before executing trace_rooms
- Submission requires both `floor_slabs` and `walls_with_openings` in inventory
- Repeating steps after confirmation voids the candidate

Current observations and environment feedback always override this skill.