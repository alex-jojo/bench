# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using spatial data from the architectural plan and submit the deliverable.

## Possible Strategies
1. **Trace Enclosed Rooms**: Use `trace_rooms` to identify room boundaries from the existing wall network.
2. **Build Floor Slabs**: Execute `build_floor_slabs` to generate floor slabs based on room boundaries.
3. **Validate and Submit**: Confirm the presence of `floor_slabs` in the inventory and use `publish` to finalize the deliverable.

## Retrieved Lessons
- **Mandatory Floor Slab Construction**: `build_floor_slabs` is required to satisfy the "room floors" deliverable (from `dependency-fp06-r03`).
- **Sequence Dependency**: `trace_rooms` must precede `build_floor_slabs` to define room boundaries (from `dependency-fp06-r12`).
- **Work Unit Constraints**: Building floor slabs consumes 1 work unit, leaving 11 units for verification steps.

## Execution Checklist
1. **Trace Rooms**: 
   - Use `trace_rooms` to produce `room_boundaries` from the existing `wall_network` in starting_stock.
   - Confirm `room_boundaries` is in the inventory before proceeding.
2. **Build Floor Slabs**: 
   - Execute `build_floor_slabs` to generate `floor_slabs` using `room_boundaries` as input.
   - Ensure `floor_slabs` is produced and added to the inventory.
3. **Inspect Inventory**: 
   - Use `inspect` to verify `floor_slabs` is present and all prior outputs are confirmed.
4. **Submit Deliverable**: 
   - Use `publish` to export the final deliverable only when `floor_slabs` is confirmed in the inventory.

## Cautions
- **Room Boundary Dependency**: Omitting `trace_rooms` will prevent `build_floor_slabs` from completing successfully.
- **Work Unit Limit**: Ensure sufficient work units (12 available) to complete all steps; `build_floor_slabs` consumes 1 unit.
- **No Redundant Steps**: Avoid repeating `trace_rooms` or `build_floor_slabs` after successful execution.
- **Validation Required**: Always inspect the inventory before publishing to prevent missing artifacts.

Current observations and environment feedback always override this skill.