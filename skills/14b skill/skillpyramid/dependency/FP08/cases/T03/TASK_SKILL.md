# Room Floor Slab Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs for enclosed rooms by reusing pre-assembled wall networks and room boundary data

## Possible Strategies
1. Reuse wall network and room boundary generation (already completed in starting_stock)
2. Confirm room boundaries are available (via trace_rooms if needed)
3. Generate floor slabs using room boundaries
4. Submit deliverables when inventory is complete

## Retrieved Lessons
- wall-network-and-room-boundary-generation: Provides foundation for identifying room boundaries from planar geometry
- dependency-fp08-r02: Demonstrates floor slab generation from assembled plan data
- dependency-fp08-r12: Shows delivery workflow with reuse of pre-assembled components

## Execution Checklist
1. Verify presence of `room_boundaries` in confirmed inventory:
   - If missing, execute `trace_rooms` using available `wall_network` (requires `wall_axes` and `split_axes` from starting_stock)
2. Execute `build_floor_slabs` to generate required output
3. Confirm `floor_slabs` is in confirmed inventory
4. Submit deliverables via `publish` when all requirements are met

## Cautions
- Ensure room boundaries are explicitly identified before slab generation
- Verify that all required inputs (assembled_plan, wall_network) are available in starting_stock
- Avoid redundant processing of already completed operations
- If `room_boundaries` are missing, prioritize `trace_rooms` before slab generation

Current observations and environment feedback always override this skill.