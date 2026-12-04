# Floor Slab Generation for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs (`floor_slabs`) for all enclosed rooms from source sheets, requiring room boundary identification through wall network processing.

## Possible Strategies
1. Derive room boundaries from wall network topology using `split_intersections` → `weld_endpoints` → `trace_rooms`
2. Use `build_floor_slabs` with `room_boundaries` as input to produce required output

## Retrieved Lessons
- **generate-room-boundaries**: Room boundary identification requires `split_axes` (from `split_intersections`) and valid wall network geometry
- **dependency-fp11-r13**: Floor slabs require `room_boundaries` as input, which depends on complete wall network processing
- **dependency-fp11-r20**: Confirmed workflow: `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`

## Execution Checklist
1. Confirm `assembled_plan` exists in starting_stock (from `stitch_sheets`)
2. Execute `extract_wall_axes` to derive wall axes from plan
3. Run `split_intersections` to process wall axes at crossings
4. Use `weld_endpoints` to create continuous wall segments
5. Apply `trace_rooms` to identify enclosed room boundaries
6. Verify `room_boundaries` is in confirmed inventory
7. Execute `build_floor_slabs` using `room_boundaries` as input
8. Confirm `floor_slabs` exists in inventory
9. Use `publish` to submit deliverable when all requirements are met

## Cautions
- Must complete wall network processing before tracing rooms
- Repeating operations that produce already-listed outputs voids the work order
- Ensure sufficient work units remain for processing steps
- `build_floor_slabs` requires both `room_boundaries` and valid wall network geometry
- Avoid premature execution of `resolve_door_positions` or `cut_openings` which are unrelated to floor slab generation

Current observations and environment feedback always override this skill.