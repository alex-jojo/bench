# Create Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete floor-plan model with walls and door openings using standardized wall preparation, door positioning, and floor slab creation.

## Possible Strategies
1. Validate starting stock includes `assembled_plan`, `door_positions`, `metric_mosaic`, `split_axes`, `wall_network`, and `wall_footprints`
2. Extrude wall footprints into full-height solids
3. Resolve door positions using existing `door_positions` and `wall_network`
4. Cut openings in walls based on door positions
5. Build room floor slabs aligned with room boundaries
6. Verify all required outputs are available before submission

## Retrieved Lessons
- **create-walls-with-openings**: Requires sequential wall preparation (build_wall_footprints → extrude_walls) and door integration (resolve_door_positions → cut_openings)
- **dependency-fp02-r12**: Confirms `extrude_walls` must precede `resolve_door_positions` and `cut_openings` to ensure wall solids exist for openings
- **dependency-fp02-r20**: Validates complete_model requires walls, floors, and openings in this order

## Execution Checklist
- **Check starting stock**: Confirm `assembled_plan`, `door_positions`, `split_axes`, `wall_network`, and `wall_footprints` are present
- **Extrude walls**: Use `extrude_walls` with `wall_footprints` to create `wall_solids` (requires 1 work unit)
- **Resolve door positions**: Execute `resolve_door_positions` with `wall_network` to confirm `door_positions` (costs 0 work units)
- **Cut openings**: Run `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings` (requires 1 work unit)
- **Build floor slabs**: Use `build_floor_slabs` with `room_boundaries` (derived from `assembled_plan`) to create `floor_slabs` (requires 1 work unit)
- **Inspect inventory**: Verify `floor_slabs`, `walls_with_openings`, `assembled_plan`, `door_positions`, `metric_mosaic`, and `room_boundaries` are present
- **Submit model**: Use `publish` when all required outputs are confirmed (costs 0 work units)

## Cautions
- Do not skip `extrude_walls` - wall_solids are required for door openings
- Validate `door_positions` exists before `cut_openings`
- Ensure `room_boundaries` are available for floor slab alignment
- Cannot repeat completed processing steps
- Submission fails if any required output is missing
- Work units are limited (12 available), use judiciously