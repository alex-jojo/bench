# Floor Slab Construction Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using the provided plan data and required processing steps.

## Possible Strategies
1. Use `trace_rooms` to identify room boundaries from the assembled plan
2. Validate wall network completeness using existing `wall_network`
3. Execute `build_floor_slabs` to create floor slabs for each room
4. Confirm all required outputs are present before publication

## Retrieved Lessons
- **Critical Dependency**: `trace_rooms` must complete before `build_floor_slabs` (dependency-fp12-r08)
- **Tool Selection**: Use `build_floor_slabs` exclusively - `build_wall_footprints` produces incorrect output (dependency-fp12-r08)
- **Inventory Validation**: Confirm `assembled_plan`, `metric_mosaic`, and `wall_network` are available before starting (dependency-fp12-r17)
- **Publication Requirements**: Ensure `floor_slabs` is the only required output for successful submission (dependency-fp12-r03)

## Execution Checklist
1. **Inspect Inventory**: Verify `assembled_plan`, `metric_mosaic`, and `wall_network` are available
2. **Trace Rooms**: Execute `trace_rooms` to generate `room_boundaries` (required input for `build_floor_slabs`)
3. **Build Floor Slabs**: Run `build_floor_slabs` using `room_boundaries` as input
4. **Validate Output**: Confirm `floor_slabs` is produced and matches required format
5. **Submit Work**: Use `publish` when all required outputs are confirmed in inventory

## Cautions
- Do not use `build_wall_footprints` - it produces incorrect output for floor slabs
- Ensure `trace_rooms` completes successfully before starting floor slab construction
- Verify all required outputs are present before attempting submission
- Avoid redundant processing of already completed operations
- Monitor remaining work units and calls to ensure sufficient resources for all steps

Current observations and environment feedback always override this skill.