# Floor Slab Construction from Room Boundaries

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using room boundaries derived from spatial analysis of the assembled plan.

## Possible Strategies
1. **Form Wall Network**: Use `split_intersections` and `weld_endpoints` to create a coherent wall network from available axes.
2. **Trace Rooms**: Apply `trace_rooms` to identify room boundaries from the wall network.
3. **Build Floor Slabs**: Execute `build_floor_slabs` using the traced room boundaries to generate the required output.

## Retrieved Lessons
- **Dependency Chain**: `weld_endpoints` → `trace_rooms` → `build_floor_slabs` (from `dependency-fp03-r20`)
- **Boundary Precedence**: Room boundaries must be explicitly traced before floor slabs can be constructed (from `dependency-fp03-r07`)
- **Axis Processing**: Wall axes must be split and endpoints welded to form a usable wall network (from `dependency-fp03-r12`)

## Execution Checklist
1. **Confirm Wall Axes**: Ensure `wall_axes` are available (implicit in starting stock or generated via `split_intersections`).
2. **Split Intersections**: Execute `split_intersections` to resolve crossings in wall axes.
3. **Weld Endpoints**: Run `weld_endpoints` to form a connected `wall_network`.
4. **Trace Rooms**: Use `trace_rooms` with the completed `wall_network` to generate `room_boundaries`.
5. **Build Floor Slabs**: Call `build_floor_slabs` using the confirmed `room_boundaries`.
6. **Verify Output**: Confirm `floor_slabs` appears in `available_outputs` before finalizing.

## Cautions
- **Missing Inputs**: If `wall_axes` are absent, `split_intersections` will fail. Ensure axes are available or generate them.
- **Single-Use Tools**: `trace_rooms` and `build_floor_slabs` are single-use; reapplying them will void the candidate.
- **Order Sensitivity**: Skipping `split_intersections` or `weld_endpoints` will prevent successful room tracing and slab construction.
- **Resource Limits**: Monitor remaining calls and work units to avoid exceeding the 14 calls and 12 work units limit.

Current observations and environment feedback always override this skill.