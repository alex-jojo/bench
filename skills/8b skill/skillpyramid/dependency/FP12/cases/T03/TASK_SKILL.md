# Floor Slab Construction for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs (`floor_slabs`) for all enclosed rooms by tracing room boundaries, resolving door positions, and executing slab creation using validated spatial data.

## Possible Strategies
1. **Trace Room Boundaries**: Use `trace_rooms` on the existing `wall_network` to identify enclosed room boundaries.
2. **Resolve Door Positions**: Apply `resolve-door-positions` to determine door placements relative to room boundaries.
3. **Build Floor Slabs**: Execute `build_floor_slabs` using the resolved room boundaries and door positions to generate slabs.
4. **Final Submission**: Verify `floor_slabs` is available in inventory before using `publish` to finalize the work order.

## Retrieved Lessons
- **Room Boundary Dependency**: `trace_rooms` must precede `build_floor_slabs` (from `dependency-fp12-r03` and `dependency-fp12-r08`).
- **Door Position Integration**: `resolve-door-positions` is required to ensure spatial accuracy in slab construction (from `dependency-fp12-r15` and `dependency-fp12-r16`).
- **Single-Use Constraints**: Repeating tools like `trace_rooms` or `resolve-door-positions` will void the workflow (from `dependency-fp12-r03`).

## Execution Checklist
1. **Validate Inputs**: Confirm `wall_network` and `split_axes` are present from starting stock.  
2. **Trace Rooms**: Execute `trace_rooms` to generate `room_boundaries`.  
3. **Resolve Doors**: Run `resolve-door-positions` using `wall_network` and `room_boundaries` to produce `door_positions`.  
4. **Build Slabs**: Call `build_floor_slabs` with `room_boundaries` and `door_positions` as inputs.  
5. **Inspect Output**: Use `inspect` to verify `floor_slabs` appears in `available_outputs`.  
6. **Submit Deliverable**: If `floor_slabs` is confirmed, use `publish` to finalize the work order.  

## Cautions
- **Missing Prerequisites**: If `room_boundaries` or `door_positions` are absent, the workflow will fail.  
- **Single-Use Tools**: Do not repeat `trace_rooms` or `resolve-door-positions` once executed.  
- **Resource Limits**: Ensure sufficient work units (12 available) and calls (14 remaining) before starting.  
- **Order Sensitivity**: Deviating from `trace_rooms → resolve-door-positions → build_floor_slabs` will invalidate the workflow.  

Current observations and environment feedback always override this skill.