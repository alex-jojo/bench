# Complete Floor-Wall Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model with floors, walls, and scheduled door openings using existing drawing components and sequential processing.

## Possible Strategies
1. Confirm required outputs from starting_stock
2. Build floor slabs from room boundaries
3. Extrude wall footprints into 3D solids
4. Cut door openings using resolved positions
5. Publish final model when all components are complete

## Retrieved Lessons
- **dependency-fp10-r19**: Requires sequential construction of floor/wall components with door openings (build_floor_slabs → build_wall_footprints → extrude_walls → cut_openings → publish)
- **dependency-fp10-r10**: Emphasizes door position resolution before wall extrusion
- **dependency-fp10-r01**: Highlights metric calibration as prerequisite for wall network formation

## Execution Checklist
- **Confirm Inputs**: Verify starting_stock contains `assembled_plan`, `door_positions`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, `wall_network`
- **Build Floor Slabs**: Execute `build_floor_slabs` to produce `floor_slabs` (requires `room_boundaries`)
- **Build Wall Footprints**: Run `build_wall_footprints` to generate `wall_footprints` (requires `wall_network`)
- **Extrude Walls**: Apply `extrude_walls` to create `wall_solids` from `wall_footprints`
- **Cut Openings**: Use `cut_openings` with `door_positions` to form `walls_with_openings` (requires `wall_solids` and `door_positions`)
- **Publish Model**: Use `publish` only when `floor_slabs`, `wall_solids`, `walls_with_openings`, and `metric_mosaic` are confirmed in inventory

## Cautions
- Ensure no redundant processing (e.g., avoid repeating `build_floor_slabs` if `floor_slabs` already exists)
- Verify all inputs exist before operations (e.g., `room_boundaries` for floor slabs, `wall_footprints` for wall extrusion)
- Maintain metric calibration throughout (starting_stock contains `metric_mosaic`, but confirm it's valid before final publication)
- Do not omit `cut_openings` even if `door_positions` are present - this step is required to create `walls_with_openings`
- Monitor remaining_calls (14 available) and work_units (12 available) to avoid exceeding limits
Current observations and environment feedback always override this skill.