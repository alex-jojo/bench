# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construction-modeling task to deliver `complete_model` containing room floors and walls with door openings using source sheets as starting stock.

## Possible Strategies
1. Trace room boundaries from wall network using [reuse skill: trace-rooms-for-room-boundaries]
2. Build floor slabs and wall footprints in parallel
3. Extrude walls to create solids
4. Resolve door positions in model coordinates
5. Cut openings in wall solids
6. Confirm all required outputs before publishing

## Retrieved Lessons
- Assembling complete models requires both `floor_slabs` and `walls_with_openings` (dependency-fp03-r14)
- Room boundary tracing must precede floor slab construction (dependency-fp03-r09)
- Door positioning must occur before wall cutting operations (dependency-fp03-r16)
- Reusing pre-existing `wall_network` and `assembled_plan` from starting_stock avoids redundant processing (dependency-fp03-r18)

## Execution Checklist
1. Confirm `wall_network` and `assembled_plan` are in starting_stock
2. Execute `build_wall_footprints` to create foundational wall geometry
3. Run `extrude_walls` to generate full-height wall solids
4. Use [reuse skill: trace-rooms-for-room-boundaries] to produce `room_boundaries` from wall network
5. Execute `build_floor_slabs` using `room_boundaries` as input
6. Run `resolve_door_positions` to locate scheduled openings in model coordinates
7. Apply `cut_openings` to `wall_solids` using `door_positions` to create `walls_with_openings`
8. Verify presence of both `floor_slabs` and `walls_with_openings` in inventory
9. Execute `publish` only when all required outputs are confirmed

## Cautions
- Repeating operations like `trace_rooms` on the same `wall_network` voids the candidate
- Publishing before confirming `floor_slabs` and `walls_with_openings` is invalid
- Ensure `extrude_walls` completes before `cut_openings` to avoid missing wall solids
- Verify `room_boundaries` is generated before `build_floor_slabs` starts
- Starting_stock may already contain `split_axes`, `east_metric`, and `west_metric` - do not reprocess these

Current observations and environment feedback always override this skill.