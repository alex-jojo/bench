# Floor Slab Preparation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using existing wall network data and room boundary tracing, following validated dependency chains.

## Possible Strategies
1. Reuse validated wall preparation workflows to obtain wall network and openings
2. Trace room boundaries from wall network data
3. Build floor slabs using room boundaries as input
4. Finalize with publication when all requirements are met

## Retrieved Lessons
- Reuse wall-preparation-sequence to obtain walls_with_openings and wall_network (dependency-fp06-r02)
- Trace_rooms is required to generate room_boundaries (dependency-fp06-r10)
- build_floor_slabs must execute after room boundaries are identified (dependency-fp06-r19)
- Publish is valid only when floor_slabs and walls_with_openings are present (dependency-fp06-r20)

## Execution Checklist
1. **Verify prerequisites**: Confirm `assembled_plan` and `metric_mosaic` are in inventory
2. **Reuse wall preparation**: Execute wall-preparation-sequence to get walls_with_openings and wall_network
3. **Trace rooms**: Run `trace_rooms` to generate `room_boundaries`
4. **Build floor slabs**: Execute `build_floor_slabs` using `room_boundaries` as input
5. **Final verification**: Inspect inventory to confirm `floor_slabs` is available
6. **Submit deliverable**: Use `publish` when all required outputs are present

## Cautions
- Cannot repeat wall preparation steps after initial execution
- Requires `assembled_plan` and `metric_mosaic` as prerequisites
- Must execute in sequential order: wall preparation → room tracing → floor slab construction
- Single-use processing rules apply to all steps
- Publication fails if `floor_slabs` or `walls_with_openings` are missing

Current observations and environment feedback always override this skill.