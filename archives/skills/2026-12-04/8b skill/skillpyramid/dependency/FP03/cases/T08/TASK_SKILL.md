# Build Floor Slabs from Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room by first tracing room boundaries from source sheets and using those boundaries to build slabs.

## Possible Strategies
1. Stitch source sheets into an assembled plan
2. Extract wall axes from the assembled plan
3. Split wall axes at intersections
4. Weld endpoints to form a wall network
5. Trace rooms to identify boundaries
6. Build floor slabs using room boundaries

## Retrieved Lessons
- **Wall Network Formation**: Requires splitting wall axes (`split_intersections`) and welding endpoints (`weld_endpoints`) to create a coherent wall network (from dependency-fp03-r12, dependency-fp03-r10)
- **Room Boundary Dependency**: Floor slabs cannot be built without first tracing room boundaries via `trace_rooms` (from dependency-fp03-r02, dependency-fp03-r07)
- **Sequential Execution**: Wall network must be fully formed before room tracing, and room boundaries must exist before slab construction (from dependency-fp03-r20)

## Execution Checklist
1. **Confirm Source Sheets**: Verify "source_sheets" is in available_outputs (starting stock)
2. **Stitch Sheets**: Execute `stitch_sheets` to produce "assembled_plan"
3. **Extract Axes**: Run `extract_wall_axes` on "assembled_plan" to get "wall_axes"
4. **Split Axes**: Use `split_intersections` on "wall_axes" to create "split_axes"
5. **Weld Endpoints**: Apply `weld_endpoints` to "split_axes" for "wall_network"
6. **Trace Rooms**: [reuse skill: trace-rooms | when: wall_network is available | provides: room_boundaries]
7. **Validate Boundaries**: Confirm "room_boundaries" appears in available_outputs
8. **Build Slabs**: Execute `build_floor_slabs` using "room_boundaries"
9. **Final Check**: Ensure "floor_slabs" is listed in available_outputs
10. **Submit**: Use `publish` to deliver "floor_slabs" when all requirements are met

## Cautions
- Cannot proceed without "source_sheets" in starting_stock
- Wall network must be fully formed before room tracing
- Room boundaries are required prerequisites for floor slab construction
- Work units are limited (12 available), so optimize step order to avoid exceeding limits
- If "room_boundaries" is already available externally, skip tracing steps but verify validity
- Submission requires all artifacts (including "floor_slabs") to be in available_outputs

## Reuse Plan
[reuse skill: trace-rooms | when: the workflow needs trace-rooms | provides: Identify room boundaries from wall networks using a reusable tracing operation.]