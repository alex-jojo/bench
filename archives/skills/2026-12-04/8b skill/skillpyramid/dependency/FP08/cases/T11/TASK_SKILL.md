# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using an assembled plan as input, following validated workflow patterns from related tasks.

## Possible Strategies
1. Extract wall axes from the assembled plan
2. Split axes at intersections to resolve crossings
3. Weld endpoints to form coherent wall network
4. Build wall footprints from the network
5. Trace rooms to identify enclosed spaces and generate boundaries
6. Construct floor slabs using room boundaries
7. Finalize with publication

## Retrieved Lessons
- **Wall Network Dependency**: Must weld endpoints (`weld_endpoints`) before building wall footprints (`build_wall_footprints`) as shown in dependency-fp08-r12
- **Room Boundary Requirement**: Floor slabs (`build_floor_slabs`) require room boundaries from `trace_rooms` (dependency-fp08-r12)
- **Publication Dependency**: Floor slabs are a mandatory output for `publish` (dependency-fp08-r03)
- **Sequential Execution**: Wall processing must precede room tracing and slab construction (sequential-processing-complete-floor-plan)

## Execution Checklist
1. **Verify Inventory**: Confirm `assembled_plan` is present (starting stock)
2. **Extract Wall Axes**: Execute `extract_wall_axes` if `wall_axes` not available
3. **Split Intersections**: Run `split_intersections` to process `wall_axes` into `split_axes`
4. **Weld Endpoints**: Use `weld_endpoints` on `split_axes` to create `wall_network`
5. **Build Wall Footprints**: Execute `build_wall_footprints` from `wall_network`
6. **Trace Rooms**: Run `trace_rooms` using `wall_footprints` to generate `room_boundaries`
7. **Construct Floor Slabs**: Execute `build_floor_slabs` with `room_boundaries` as input
8. **Final Publication**: Use `publish` after confirming `floor_slabs` is in inventory

## Cautions
- Monitor work units (12 available) - each tool call consumes 1 unit
- Do not skip wall network construction (`weld_endpoints`) as it's required for footprints
- Verify all intermediate outputs exist before dependent steps
- Ensure `assembled_plan` is present in inventory before starting
- Publication will fail without `floor_slabs` (dependency-fp08-r03)

Current observations and environment feedback always override this skill.