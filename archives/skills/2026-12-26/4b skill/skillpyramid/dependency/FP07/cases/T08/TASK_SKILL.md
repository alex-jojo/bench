# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room by resolving wall axes, room boundaries, and door openings through sequential architectural processing.

## Possible Strategies
1. Trace room boundaries from the wall network.  
2. Extract and split wall axes to define intersections.  
3. Weld wall endpoints into a coherent network.  
4. Resolve door positions using split axes and wall network.  
5. Extrude walls to create full-height solids.  
6. Cut door openings in wall solids.  
7. Build floor slabs using room boundaries and wall network.  
8. Confirm all outputs and publish the deliverable.

## Retrieved Lessons
- **build-floor-slabs-and-door-positions**: Integrates sequential wall/room processing to ensure dependencies are resolved before slab generation.  
- **trace_rooms**: Extracts room boundaries from wall networks.  
- **weld_endpoints**: Joins wall axes into a unified network.  
- **resolve_door_positions**: Locates doors using split axes and wall network.  
- **extrude_walls**: Creates full-height wall solids.  
- **cut_openings**: Carves door openings in wall solids.  
- **build_floor_slabs**: Produces final floor slab output.

## Execution Checklist
- **Trace rooms**: Use `trace_rooms` to extract room boundaries from the wall network.  
- **Extract wall axes**: Call `extract_wall_axes` to retrieve wall axes across the plan.  
- **Split intersections**: Execute `split_intersections` to define split axes at crossings.  
- **Weld endpoints**: Run `weld_endpoints` to join wall axes into a wall network.  
- **Resolve door positions**: Use `resolve_door_positions` with split axes and wall network.  
- **Extrude walls**: Generate full-height wall solids via `extrude_walls`.  
- **Cut openings**: Apply `cut_openings` to create door openings in wall solids.  
- **Build floor slabs**: Execute `build_floor_slabs` with room boundaries and wall network.  
- **Publish**: Confirm `floor_slabs` is in available_outputs and call `publish`.

## Cautions
- **Single-use processing**: Once `floor_slabs` or `walls_with_openings` are produced, they cannot be reprocessed.  
- **Resource limits**: Manage `work_units` and `remaining_calls` efficiently to avoid exceeding constraints.  
- **Dependency order**: Skipping `trace_rooms` or `weld_endpoints` invalidates the workflow.  
- **Invalid actions**: Do not repeat completed steps or use missing inputs (e.g., `split_axes` before `split_intersections`).  
- **Final check**: Only call `publish` when all required outputs (`floor_slabs`, `walls_with_openings`) are confirmed in `available_outputs`.  

Current observations and environment feedback always override this skill.