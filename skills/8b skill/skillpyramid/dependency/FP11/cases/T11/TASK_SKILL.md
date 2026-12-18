# Floor Slab Construction Flow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using an assembled plan and calibrated fragments.

## Possible Strategies
1. Trace room boundaries from the assembled plan to define room enclosures
2. Construct floor slabs using the traced room boundaries as input
3. Ensure all prerequisite wall processing (axes, intersections, network) is completed

## Retrieved Lessons
- **Room Boundaries Requirement**: Floor slabs require room boundaries as input (dependency-fp11-r01, dependency-fp11-r20)
- **Sequential Processing**: Weld endpoints → trace rooms → build floor slabs (dependency-fp11-r13)
- **Precondition for Completion**: Floor slabs must be built before final publication (dependency-fp11-r02)

## Execution Checklist
1. **Check Inventory**: Use `inspect` to confirm `room_boundaries` is available
2. **Trace Rooms**: If `room_boundaries` missing, execute `trace_rooms` using `assembled_plan`
3. **Build Floor Slabs**: Execute `build_floor_slabs` with `room_boundaries` as input
4. **Verify Output**: Use `inspect` to confirm `floor_slabs` is in available_outputs
5. **Submit Deliverable**: Use `publish` when all required outputs are confirmed

## Cautions
- Requires proper calibration of east/west fragments (east_metric, west_metric)
- Must complete wall network processing (weld_endpoints, split_intersections) before tracing rooms
- Cannot build floor slabs without valid room boundaries
- Ensure all prior processing steps (axes extraction, door position resolution) are completed
- Monitor remaining calls and work units to avoid exceeding limits

Current observations and environment feedback always override this skill.