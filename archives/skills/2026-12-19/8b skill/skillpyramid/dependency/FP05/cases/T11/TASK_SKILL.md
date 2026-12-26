# Floor Slab Construction Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for all enclosed rooms using sequential processing of wall networks, room boundaries, and slab fabrication tools.

## Possible Strategies
1. Extract wall axes from the assembled plan
2. Split intersections to refine wall network
3. Weld endpoints to form continuous wall network
4. Build wall footprints from wall network
5. Trace rooms to identify enclosed spaces
6. Build floor slabs based on room boundaries

## Retrieved Lessons
- **floor-plan-model-assembly**: Requires sequential processing of walls, rooms, and openings
- **dependency-fp05-r02**: Valid sequence for floor slabs when starting with assembled_plan
- **dependency-fp05-r18**: Confirms room boundaries are prerequisite for floor slabs
- **dependency-fp05-r12**: Establishes wall footprints as prerequisite for room tracing

## Execution Checklist
1. **Confirm assembled_plan is available** (already in starting stock)
2. **Extract wall axes** from assembled_plan using `extract_wall_axes`
3. **Split intersections** in wall axes using `split_intersections`
4. **Weld endpoints** to form continuous wall network using `weld_endpoints`
5. **Build wall footprints** from wall network using `build_wall_footprints`
6. **Trace rooms** to identify room boundaries using `trace_rooms`
7. **Build floor slabs** using room boundaries from `trace_rooms` output
8. **Verify floor_slabs** is in inventory before publishing

## Cautions
- Do not skip wall network formation (steps 2-4)
- Ensure all intermediate outputs are present before proceeding
- Avoid repeating completed operations (single-use constraint)
- Confirm `floor_slabs` is available before using `publish`

Current observations and environment feedback always override this skill.