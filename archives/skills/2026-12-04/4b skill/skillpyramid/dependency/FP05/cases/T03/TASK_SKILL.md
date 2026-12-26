# Build Floor Slabs for Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using sequential tool application, leveraging existing wall network and axes data from starting_stock.

## Possible Strategies
1. Confirm available outputs include wall_network and wall_axes.
2. Trace room boundaries using wall axes and network.
3. Apply build_floor_slabs tool to produce floor slabs.
4. Verify floor_slabs is confirmed in available_outputs.
5. Execute publish when deliverable is fully realized.

## Retrieved Lessons
- **sequence-based-floor-plan-assembly**: Requires sequential wall preparation (wall axes, split intersections, weld endpoints) before floor slab generation.
- **dependency-fp05-r09**: Floor slabs depend on room boundaries (trace_rooms) and wall network (weld_endpoints).
- **dependency-fp05-r18**: Critical sequence of tools (weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs) ensures spatial coherence.

## Execution Checklist
1. **Confirm available_outputs**: Ensure wall_network and wall_axes are present (confirmed in starting_stock).
2. **Trace rooms**: Run `trace_rooms` to generate room_boundaries (required for floor slab placement).
3. **Build floor slabs**: Execute `build_floor_slabs` to produce floor_slabs.
4. **Verify output**: Confirm `floor_slabs` is in available_outputs.
5. **Publish**: Use `publish` when all artifacts (floor_slabs) are confirmed.

## Cautions
- Do not repeat completed processing (e.g., `weld_endpoints` already in starting_stock).
- Ensure room_boundaries are generated via `trace_rooms` before applying `build_floor_slabs`.
- Missing intermediate outputs (e.g., room_boundaries) void the candidate and end the order.
- Use `inspect` to verify inventory state before proceeding.