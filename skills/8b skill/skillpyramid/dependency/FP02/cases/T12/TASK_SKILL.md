# Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete floor-plan model with walls, floors, and all scheduled door openings integrated, using pre-existing plan fragments and derived geometries.

## Possible Strategies
1. Validate starting inventory contains all required inputs
2. Extrude wall footprints to create full-height walls
3. Cut openings in walls using resolved door positions
4. Combine with existing plan elements for final output

## Retrieved Lessons
- **Wall Extrusion Sequence**: Must extrude walls (`extrude_walls`) before cutting openings (`cut_openings`) to create required wall solids
- **Dependency Chain**: Requires sequential execution of wall preparation, door positioning, and opening cuts
- **Inventory Validation**: Final publication requires explicit creation of floor slabs and walls with openings

## Execution Checklist
- [ ] Confirm `assembled_plan`, `door_positions`, `metric_mosaic`, `room_boundaries`, `split_axes`, `wall_axes`, `wall_network` are available
- [ ] Execute `extrude_walls` to generate `wall_solids` (required for openings)
- [ ] Verify `wall_solids` appears in `available_outputs`
- [ ] Run `cut_openings` to produce `walls_with_openings` using existing door positions
- [ ] Confirm `walls_with_openings` is in `available_outputs`
- [ ] Execute `build_floor_slabs` to create floor elements
- [ ] Validate `floor_slabs` appears in `available_outputs`
- [ ] Use `inspect` to verify all required outputs (floor_slabs, walls_with_openings, room_boundaries, metric_mosaic) are present
- [ ] Call `publish` when all artifacts are confirmed

## Cautions
- Ensure 12 work units are sufficient for all operations
- Do not skip `extrude_walls` even if `wall_solids` appears in starting_stock
- Verify `wall_network` and `split_axes` are available before wall extrusion
- Final publication requires explicit creation of floor slabs and walls with openings
- Work order will end after successful publication