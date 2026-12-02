# Generate Floor Slabs from Room Boundaries

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using room boundaries and wall network data from the starting inventory, ensuring compliance with the required deliverable.

## Possible Strategies
1. **Trace Room Boundaries**: Use `trace_rooms` to identify enclosed rooms and their boundaries from the existing wall network.
2. **Validate Wall Network**: Ensure wall endpoints are properly connected using `weld_endpoints` to form a cohesive wall network.
3. **Construct Floor Slabs**: Execute `build_floor_slabs` with the defined room boundaries to produce the required floor slabs.
4. **Finalize Delivery**: Use `publish` to export the completed floor slabs once all prerequisites are confirmed.

## Retrieved Lessons
- **Room Boundaries Dependency**: `build_floor_slabs` requires prior room boundary identification via `trace_rooms` (from `dependency-fp04-r03` and `dependency-fp04-r15`).
- **Wall Network Validation**: `weld_endpoints` ensures wall connectivity, a prerequisite for accurate floor slab construction (from `dependency-fp04-r11`).
- **Publication Prerequisite**: `floor_slabs` must be explicitly generated before `publish` (from `dependency-fp04-r04`).

## Execution Checklist
- **Confirm Room Boundaries**:  
  - Check if `room_boundaries` exists in `available_outputs`.  
  - If absent, execute `trace_rooms` to generate it.  
- **Validate Wall Network**:  
  - Ensure `wall_network` is present and fully connected.  
  - If incomplete, run `weld_endpoints` to join endpoints.  
- **Build Floor Slabs**:  
  - Execute `build_floor_slabs` using `room_boundaries` as input.  
  - Verify `floor_slabs` is produced and added to `available_outputs`.  
- **Publish Deliverable**:  
  - Confirm `floor_slabs` is in the inventory.  
  - Use `publish` to finalize the work order.  

## Cautions
- **Missing Prerequisites**: If `room_boundaries` or `wall_network` are absent, the workflow will fail. Ensure all dependencies are met before proceeding.  
- **Redundant Operations**: Avoid repeating `trace_rooms` or `weld_endpoints` if their outputs are already in the starting stock.  
- **Resource Limits**: Monitor `work_units` and `remaining_calls` to avoid exceeding constraints during execution.  
- **Order Dependency**: `build_floor_slabs` must precede `publish`; skipping it will result in a rejected submission.  

Current observations and environment feedback always override this skill.