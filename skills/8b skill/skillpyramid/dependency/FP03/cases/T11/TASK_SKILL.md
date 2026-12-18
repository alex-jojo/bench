# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using an assembled plan and metric calibrations.

## Possible Strategies
1. Use the assembled_plan to trace room boundaries
2. Build floor slabs using the traced room boundaries
3. Publish the completed floor slabs as the deliverable

## Retrieved Lessons
- **Room Boundaries Requirement**: Floor slabs require room boundaries (dependency-fp03-r12)
- **Assembled Plan Foundation**: The assembled_plan is foundational for room tracing (dependency-fp03-r03)
- **Metric Calibration**: Metric fragments (east_metric, west_metric) are prerequisites for final output (dependency-fp03-r19)

## Execution Checklist
1. **Inspect Inventory**: Confirm assembled_plan is available in available_outputs
2. **Trace Rooms**: Execute `trace_rooms` to generate room_boundaries
3. **Build Floor Slabs**: Use `build_floor_slabs` with room_boundaries as input
4. **Publish**: Use `publish` when floor_slabs is in inventory

## Cautions
- Ensure room_boundaries is generated before building floor slabs
- Verify assembled_plan is available for room tracing
- Avoid redundant processing of completed operations
- Do not attempt to build floor slabs without room_boundaries

Current observations and environment feedback always override this skill.