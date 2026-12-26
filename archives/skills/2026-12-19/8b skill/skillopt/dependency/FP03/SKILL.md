

## Required Processing Sequence
1. For `complete_model` target:
   - `build_floor_slabs` (requires room_boundaries) must precede `cut_openings`
2. For `walls_with_openings` target:
   - `extrude_walls` (requires wall_solids) must precede `cut_openings`
3. `cut_openings` is mandatory for all wall-related targets
4. `resolve_door_positions` requires wall_network (from weld_endpoints) and wall_axes (from extract_wall_axes)
5. `build_floor_slabs` requires room_boundaries (from trace_rooms) and wall_network (from weld_endpoints)
6. `publish` requires all target-specific outputs to be in inventory

## Dependencies
- `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`) and `wall_network` (from `weld_endpoints`) to produce `floor_slabs`
- `resolve_door_positions` requires `room_boundaries` (from `trace_rooms`) and `wall_network` (from `weld_endpoints`) to generate `door_positions`
- `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) to create `walls_with_openings`
- `stitch_sheets` is required if `assembled_plan` is not in starting_stock
- `publish` requires all task-specific outputs (e.g., `floor_slabs` or `door_positions`) to be present in available_outputs

## State Transitions
- `trace_rooms` → adds `room_boundaries` to available_outputs
- `weld_endpoints` → adds `wall_network` to available_outputs
- `resolve_door_positions` → adds `door_positions` to available_outputs
- `build_floor_slabs` → adds `floor_slabs` to available_outputs
- `cut_openings` → adds `walls_with_openings` to available_outputs
- `publish` → ends work_order_ended = true when all required outputs are in inventory

## Submission Requirements
- `publish` can only occur if:
   1. Required_output is in available_outputs
   2. All dependencies for required_output are satisfied
   3. No processing operations are pending
   4. All task-specific outputs are present
