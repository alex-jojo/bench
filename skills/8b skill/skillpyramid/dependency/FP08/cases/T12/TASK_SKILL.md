# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with integrated walls, floors, room boundaries, and door openings using sequential processing of structural and functional components.

## Possible Strategies
1. **Structural Foundation**: Extrude wall footprints into full-height solids using precomputed wall networks
2. **Spatial Definition**: Trace room boundaries from wall solids to establish spatial context
3. **Floor Integration**: Construct floor slabs based on room boundaries and wall footprints
4. **Functional Integration**: Resolve door positions using wall solids and spatial data, then cut openings
5. **Final Validation**: Confirm all required outputs are present before publication

## Retrieved Lessons
- **Wall Network Preparation**: Must weld endpoints (`weld_endpoints`) before extruding walls (from dependency-fp08-r13)
- **Sequential Dependency**: Walls must be extruded before rooms can be traced (from dependency-fp08-r16)
- **Door Integration**: Door positions must be resolved before cutting openings (from dependency-fp08-r10)
- **Validation Requirement**: Final publication requires all components (floor_slabs, walls_with_openings, room_boundaries) (from dependency-fp08-r18)

## Execution Checklist
- **Verify Starting Stock**: Confirm `assembled_plan`, `door_positions`, `metric_mosaic`, `wall_network` are available
- **Extrude Walls**: Execute `extrude_walls` to generate `wall_solids` from `wall_footprints`
- **Trace Rooms**: Run `trace_rooms` using `wall_solids` to create `room_boundaries`
- **Build Floors**: Perform `build_floor_slabs` with `room_boundaries` and `wall_footprints`
- **Resolve Doors**: Use `resolve_door_positions` with `wall_solids` to determine opening locations
- **Cut Openings**: Apply `cut_openings` to create `walls_with_openings` using door positions
- **Final Inspection**: Use `inspect` to confirm all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are present
- **Publish Model**: Execute `publish` only when all components are validated

## Cautions
- **Dependency Risks**: Missing `wall_solids` will prevent room tracing and floor slab construction
- **Order Sensitivity**: Reversing door resolution/opening steps will fail due to missing prerequisites
- **Validation Strictness**: Missing any required output will cause publication to fail
- **Resource Limits**: Monitor remaining calls (14) and work units (12) to avoid exceeding limits

Current observations and environment feedback always override this skill.