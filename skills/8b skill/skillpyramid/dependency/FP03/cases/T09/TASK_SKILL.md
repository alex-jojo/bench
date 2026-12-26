# Complete Architectural Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated drawings, wall networks, room boundaries, floor slabs, and scheduled door openings using sequential processing.

## Possible Strategies
1. Use pre-assembled plan (`assembled_plan`) and calibrated east fragment (`east_metric`) from starting_stock
2. Extract wall axes and split intersections to create wall network
3. Trace rooms and extrude walls into solids
4. Build floor slabs based on room boundaries
5. Resolve door positions and cut openings in wall solids
6. Validate all required outputs before final publication

## Retrieved Lessons
- **Floor slabs are critical**: Missing `floor_slabs` directly causes publication rejection (dependency-fp03-r02)
- **Sequential dependency**: `resolve_door_positions` must precede `cut_openings` (dependency-fp03-r14)
- **Wall network foundation**: `weld_endpoints` creates necessary connectivity for room tracing (dependency-fp03-r19)
- **Assembled plan priority**: Starting_stock includes `assembled_plan` which reduces calibration steps (dependency-fp03-r18)

## Execution Checklist
- **Check starting inventory**: Confirm `assembled_plan` and `east_metric` are available
- **Extract wall axes**: Use `extract_wall_axes` to create `wall_axes`
- **Split intersections**: Run `split_intersections` to produce `split_axes`
- **Weld endpoints**: Execute `weld_endpoints` for `wall_network`
- **Trace rooms**: Use `trace_rooms` to generate `room_boundaries`
- **Extrude walls**: Run `extrude_walls` for `wall_solids`
- **Build floor slabs**: Execute `build_floor_slabs` to produce `floor_slabs`
- **Resolve door positions**: Use `resolve_door_positions` for `door_positions`
- **Cut openings**: Run `cut_openings` to create `walls_with_openings`
- **Final validation**: Confirm all outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are in inventory
- **Submit model**: Use `publish` only when all required artifacts are confirmed

## Cautions
- **Critical path**: Missing any step from wall network → rooms → floors → openings voids the model
- **Resource limits**: 12 work units available - avoid unnecessary operations
- **No calibration needed**: Starting_stock includes `assembled_plan` and `east_metric` - skip west calibration
- **Submission dependency**: All required outputs must be in `available_outputs` before using `publish`
- **Irreversible failure**: Repeating steps or using missing inputs permanently ends the order

Current observations and environment feedback always override this skill.