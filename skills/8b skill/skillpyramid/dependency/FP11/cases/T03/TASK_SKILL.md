# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using calibrated wall networks and assembled plans.

## Possible Strategies
1. Verify existing room boundaries via `inspect`
2. Execute `trace_rooms` to identify boundaries if missing
3. Confirm metric alignment with calibrated fragments
4. Construct floor slabs using `build_floor_slabs`

## Retrieved Lessons
- **dependency-fp11-r01**: Requires axis splitting and metric calibration as prerequisites
- **dependency-fp11-r20**: Floor slabs depend on networked wall structures and plan assembly
- **dependency-fp11-r02**: Floor slabs are a required precondition for model completion

## Execution Checklist
1. **Verify inventory**: Use `inspect` to confirm `assembled_plan`, `wall_network`, `east_metric`, and `west_metric` are present
2. **Trace rooms**: If `room_boundaries` is missing, execute `trace_rooms` to generate it
3. **Build slabs**: Run `build_floor_slabs` using `room_boundaries` as input
4. **Final verification**: Inspect again to confirm `floor_slabs` is in inventory
5. **Submit deliverable**: Use `publish` when all requirements are met

## Cautions
- Assumes `wall_network` and `assembled_plan` are already calibrated
- Requires `inspect` after each operation to verify outputs
- If `room_boundaries` is missing, `trace_rooms` must execute before `build_floor_slabs`
- Ensure all metric calibrations (`east_metric`, `west_metric`) are available before proceeding

Current observations and environment feedback always override this skill.