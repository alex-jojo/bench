

## Dependencies
- `resolve_door_positions` requires `assembled_plan` and `wall_network`
- `weld_endpoints` requires `split_axes` and `wall_axes`, produces `wall_network`
- `split_intersections` requires `wall_axes`, produces `split_axes`
- `extract_wall_axes` produces `wall_axes`
- `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`)
- `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`)
- `trace_rooms` requires `wall_footprints` (from `build_wall_footprints`)
- `build_wall_footprints` requires `wall_network` (from `weld_endpoints`)
- `publish` requires `walls_with_openings` or `floor_slabs` in `available_outputs`

## Dependency Precedence
1. `extract_wall_axes` → `split_intersections` → `split_axes` → `weld_endpoints` → `wall_network` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs`
2. `build_wall_footprints` → `extrude_walls` → `cut_openings`
3. `resolve_door_positions` must precede `cut_openings`
4. `build_floor_slabs` must precede `publish` for floor models

## Ordered Decisions
- If `required_output` is `complete_model`: Verify `floor_slabs` and `walls_with_openings` exist
- If `required_output` is `walls_with_openings`: Verify `walls_with_openings` exists
- If `wall_footprints` absent: Require `extract_wall_axes` → `split_intersections` → `split_axes` → `weld_endpoints` → `wall_network` → `build_wall_footprints`
- If `door_positions` absent: Require `resolve_door_positions` before `cut_openings`
- `walls_with_openings` is only valid if `cut_openings` was executed

## State Transition: publish
- Precondition: `required_output` in `available_outputs`
- Effect: Ends order with `task_success`
- Failure: `publication_rejected` if `required_output` missing
- Requires: All dependencies for `required_output` must be fully processed
