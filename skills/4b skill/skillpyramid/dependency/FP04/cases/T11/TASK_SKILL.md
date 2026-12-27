# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the assembled plan and room boundaries.

## Possible Strategies
1. **Trace Rooms**: Identify enclosed spaces and their boundaries using `trace_rooms`.
2. **Build Floor Slabs**: Use room boundaries to generate floor slabs with `build_floor_slabs`.
3. **Publish**: Confirm all artifacts are in the inventory before finalizing.

## Retrieved Lessons
- **Trace Rooms**: Required to identify room boundaries for floor slab generation (dependency-fp04-r03).
- **Build Floor Slabs**: Directly produces `floor_slabs` as the required output (build_floor_slabs tool).
- **Publish**: Must be called only after all artifacts (e.g., `floor_slabs`, `room_boundaries`) are confirmed in the inventory (common_instructions).

## Execution Checklist
1. **Check Inventory**: Ensure `assembled_plan` and `room_boundaries` are available (from starting_stock or prior steps).
2. **Call `trace_rooms`**: If `room_boundaries` are not present, execute `trace_rooms` to generate them.
3. **Call `build_floor_slabs`**: Use room boundaries to generate floor slabs.
4. **Call `publish`**: Confirm `floor_slabs` is in the inventory and all requirements are met.

## Cautions
- **Single-Use Processing**: Do not repeat `build_floor_slabs` or other steps already completed.
- **Inventory Dependency**: Ensure `room_boundaries` are available before calling `build_floor_slabs`.
- **Publication Requirement**: `publish` must be called only when all artifacts are confirmed in the inventory.
- **Resource Limits**: Monitor remaining calls and work units to avoid exceeding constraints.

Current observations and environment feedback always override this skill.