# Deliver Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using room boundaries and wall network data.

## Possible Strategies
1. Use `trace_rooms` to identify room boundaries.
2. Use `build_floor_slabs` to create floor slabs with available wall network and room data.

## Retrieved Lessons
- **trace_rooms**: Identifies room boundaries required for floor slab construction.
- **build_floor_slabs**: Produces floor slabs using wall network and room data.
- **wall_network**: Provides spatial context for accurate floor slab placement.

## Execution Checklist
1. **Inspect Inventory**: Confirm `wall_network` and `assembled_plan` are available (already in starting stock).
2. **Trace Rooms**: Run `trace_rooms` to generate `room_boundaries` (required input for `build_floor_slabs`).
3. **Build Floor Slabs**: Execute `build_floor_slabs` using `wall_network` and `room_boundaries` from previous steps.
4. **Publish**: Use `publish` only after `floor_slabs` is confirmed in the inventory.

## Cautions
- Ensure `room_boundaries` are available before calling `build_floor_slabs`.
- Verify all required inputs (wall network, room boundaries) are present in starting_stock.
- Do not repeat `build_floor_slabs` after `floor_slabs` is already in the inventory (single-use processing rule).
- Confirm `floor_slabs` is in the confirmed inventory before publishing.

Current observations and environment feedback always override this skill.