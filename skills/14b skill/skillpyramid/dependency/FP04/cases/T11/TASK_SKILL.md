# Floor Slab Generation from Assembled Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Floor Slab Fabrication using an assembled plan with pre-defined room boundaries.

## Possible Strategies
1. Directly generate floor slabs from assembled_plan if room boundaries are implicitly defined within it.
2. If room boundaries are not present, first extract wall axes, split intersections, weld endpoints, and trace rooms to define boundaries before generating slabs.

## Retrieved Lessons
- **dependency-fp04-r03**: When `assembled_plan` is available, it may implicitly contain room boundary data, allowing direct use of `build_floor_slabs` without additional preprocessing.
- **dependency-fp04-r11**: Confirms that `build_floor_slabs` depends on `room_boundaries`, which must be generated via `trace_rooms` if not present in starting_stock.

## Execution Checklist
1. **Check for room_boundaries** in confirmed inventory:
   - If present, proceed to step 2.
   - If absent, execute the following subsequence:
     - `extract_wall_axes` (produces `wall_axes`)
     - `split_intersections` (produces `split_axes`)
     - `weld_endpoints` (produces `wall_network`)
     - `trace_rooms` (produces `room_boundaries`)
2. **Execute `build_floor_slabs`** to generate `floor_slabs`.
3. **Verify** that `floor_slabs` is in confirmed inventory.
4. **Submit** via `publish` only when `floor_slabs` is confirmed.

## Cautions
- Assumes `assembled_plan` contains implicit room boundary data; if not, additional steps (`trace_rooms`) are required.
- Does not account for potential need to first extract wall axes or split intersections.
- May fail if room boundaries require explicit extraction first (e.g., if `assembled_plan` lacks boundary data).
- Ensure `build_floor_slabs` is executed only after all prerequisites (e.g., `room_boundaries`) are confirmed.

Current observations and environment feedback always override this skill.