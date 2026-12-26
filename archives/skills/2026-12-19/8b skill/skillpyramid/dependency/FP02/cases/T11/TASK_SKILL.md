# Floor Slab Delivery Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs for every enclosed room by tracing room boundaries, constructing wall networks, and building slabs using structural dependencies.

## Possible Strategies
1. Trace room boundaries from assembled_plan to define spatial constraints
2. Process wall axes into a network through splitting and welding operations
3. Build floor slabs using room boundaries and wall network as foundational inputs
4. Validate all prerequisites before executing build_floor_slabs

## Retrieved Lessons
- **dependency-fp02-r05**: Requires wall_network and room_boundaries as prerequisites for floor slabs
- **dependency-fp02-r11**: Confirms trace_rooms must precede build_floor_slabs in this context
- **dependency-fp02-r08**: Establishes extrude_walls as a critical predecessor to floor slab construction

## Execution Checklist
- [ ] Confirm assembled_plan and source_sheets are in available_outputs
- [ ] Execute trace_rooms to generate room_boundaries (required for slab alignment)
- [ ] Process wall_axes through split_intersections and weld_endpoints to create wall_network
- [ ] Verify wall_network and room_boundaries exist in inventory
- [ ] Execute build_floor_slabs using validated dependencies
- [ ] Inspect available_outputs to confirm floor_slabs production
- [ ] Use publish tool only when floor_slabs is confirmed in inventory

## Cautions
- Do not skip trace_rooms even if assembled_plan is present
- Ensure wall_network is fully constructed before slab building
- Avoid redundant operations - each tool is single-use
- Verify available_outputs after every operation to prevent missing dependencies
- Monitor remaining_calls to optimize sequence for call limits

Current observations and environment feedback always override this skill.