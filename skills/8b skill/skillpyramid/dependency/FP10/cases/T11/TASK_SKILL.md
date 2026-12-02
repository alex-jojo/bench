# Floor Slab Delivery Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using an assembled plan and required structural data.

## Possible Strategies
1. Validate the presence of `assembled_plan` and other foundational data
2. Create a coherent wall network through endpoint welding and axis splitting
3. Trace room boundaries from the wall network
4. Construct floor slabs using room boundaries
5. Verify completion before final submission

## Retrieved Lessons
- **floor-plan-construction-workflow**: Modular operations for floor plan assembly require sequential processing of wall networks, room boundaries, and structural bases
- **dependency-fp10-r04**: Floor slabs are a critical precondition for model completion; must be created before publication
- **dependency-fp10-r11**: Room boundaries (`room_boundaries`) are prerequisites for `build_floor_slabs`; require wall network formation
- **dependency-fp10-r03**: Sequential processing of `weld_endpoints`, `split_intersections`, and `trace_rooms` is necessary for proper slab construction

## Execution Checklist
- Confirm `assembled_plan` is in inventory
- Execute `weld_endpoints` to create `wall_network`
- Run `split_intersections` to produce `split_axes`
- Apply `extract_wall_axes` to generate `wall_axes`
- Use `trace_rooms` to derive `room_boundaries`
- Call `build_floor_slabs` with `room_boundaries` to create `floor_slabs`
- Verify `floor_slabs` is present in inventory
- Execute `publish` to deliver the final output

## Cautions
- Ensure all prerequisite outputs (wall network, room boundaries) are present before building slabs
- Do not skip `trace_rooms` even if `assembled_plan` is available
- Avoid redundant processing of completed operations
- Confirm `floor_slabs` is in inventory before using the publish tool

Current observations and environment feedback always override this skill.