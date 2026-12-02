# Floor Slab Construction with Wall Network Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using an assembled plan and prepared wall network, ensuring all prerequisites are met before final delivery.

## Possible Strategies
1. Assemble fragmented source sheets into a unified plan using `stitch_sheets`
2. Extract wall axes from the assembled plan with `extract_wall_axes`
3. Prepare wall network by splitting intersections and welding endpoints
4. Trace room boundaries from the wall network
5. Build floor slabs using the finalized room boundaries

## Retrieved Lessons
- **Wall Network Preparation**: Must execute `split_intersections → weld_endpoints → build_wall_footprints → trace_rooms` sequence (from dependency-fp07-r01)
- **Sequence Dependency**: `trace_rooms` must precede `build_floor_slabs` to ensure room boundaries are available (from dependency-fp07-r13)
- **Assembled Plan Requirement**: Requires `assembled_plan` as foundational input (from dependency-fp07-r08)

## Execution Checklist
1. Confirm `source_sheets` is available in starting stock
2. Execute `stitch_sheets` to produce `assembled_plan`
3. Apply `extract_wall_axes` to `assembled_plan` for `wall_axes`
4. Run `split_intersections` on `wall_axes` to create `split_axes`
5. Use `weld_endpoints` with `split_axes` to form `wall_network`
6. Call `trace_rooms` on `wall_network` to generate `room_boundaries`
7. Execute `build_floor_slabs` using `room_boundaries` to produce `floor_slabs`
8. Verify all outputs (`assembled_plan`, `wall_network`, `room_boundaries`, `floor_slabs`) are in inventory
9. Use `publish` to deliver `floor_slabs` when all prerequisites are confirmed

## Cautions
- Missing any prerequisite output (e.g., `assembled_plan`, `wall_network`) will void the candidate
- Cannot repeat completed processing steps
- Ensure `room_boundaries` is available before calling `build_floor_slabs`
- Verify `floor_slabs` is in inventory before submission
Current observations and environment feedback always override this skill.