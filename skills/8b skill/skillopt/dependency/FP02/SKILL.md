

## Core Dependencies
- `build_floor_slabs` requires `room_boundaries` from `trace_rooms`
- `resolve_door_positions` requires `wall_network` from `weld_endpoints`
- `walls_with_openings` requires `cut_openings` after `resolve_door_positions` with `door_positions` present
- `floor_slabs` requires `wall_solids` as input
- `door_positions` requires `wall_axes` or `wall_network` as input
- `complete_model` requires `floor_slabs` and `walls_with_openings` as inputs

## Ordered Operations
1. `extract_wall_axes` → 2. `split_intersections` → 3. `weld_endpoints`
4. `trace_rooms` (for floor_slabs) or `resolve_door_positions` (for door_positions)
5. `build_floor_slabs` or `resolve_door_positions` respectively
6. `cut_openings` after door_positions and wall_solids
7. `publish` when final output is available

### walls_with_openings dependency
- **build_wall_footprints** must be called first if wall_footprints is not in starting_stock
- **extrude_walls** requires wall_footprints to produce wall_solids
- **resolve_door_positions** needs wall_solids to determine openings
- **cut_openings** requires wall_solids and door_positions to create walls_with_openings
- **publish** is valid only when walls_with_openings is in available_outputs

### floor_slabs dependency
- **weld_endpoints** must be called if wall_network is not in starting_stock
- **trace_rooms** requires wall_network to produce room_boundaries
- **build_floor_slabs** needs room_boundaries to generate floor_slabs
- **publish** is valid only when floor_slabs is in available_outputs

## Submission Rule
- `publish` requires the task-specific output (`floor_slabs` or `walls_with_openings`) to be in `available_outputs`, all prerequisite operations to have executed successfully, and `work_units` ≥ 0.
