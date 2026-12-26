# Room Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural-modeling task to deliver floor slabs (`floor_slabs`) for all enclosed rooms identified in the assembled plan.

## Possible Strategies
1. Ensure wall axes are extracted from the assembled plan
2. Process wall axes through splitting intersections and welding endpoints to form a complete wall network
3. Trace room boundaries from the wall network
4. Generate floor slabs for each identified room
5. Submit via `publish` when all required outputs are confirmed

## Retrieved Lessons
- **floor-plan-model-assembly-workflow**: Confirms sequential dependencies for wall-axis processing and room boundary identification
- **dependency-fp11-r11**: Validates that `trace_rooms` must precede `build_floor_slabs` and that door-related operations are irrelevant for this deliverable
- **dependency-fp11-r13**: Establishes the critical sequence `weld_endpoints → trace_rooms → build_floor_slabs` when starting with `assembled_plan`

## Execution Checklist
1. **Verify assembled_plan is complete** (already in starting_stock)
2. **Extract wall axes** (via `extract_wall_axes`) if not already present in inventory
3. **Split wall axes intersections** (via `split_intersections`) to create `split_axes`
4. **Weld wall endpoints** (via `weld_endpoints`) to form `wall_network`
5. **Trace enclosed rooms** (via `trace_rooms`) to generate `room_boundaries`
6. **Build floor slabs** (via `build_floor_slabs`) using room boundaries
7. **Confirm inventory contains `floor_slabs`** before submission
8. **Publish deliverable** using `publish` tool when all requirements are met

## Cautions
- Never execute `resolve_door_positions` or `cut_openings` as they are irrelevant to floor slab delivery
- Ensure `split_intersections` and `weld_endpoints` complete successfully before tracing rooms
- Publication fails if `floor_slabs` is not confirmed in inventory
- Avoid redundant processing of already completed operations (e.g., `stitch_sheets` is already in starting_stock)

Current observations and environment feedback always override this skill.