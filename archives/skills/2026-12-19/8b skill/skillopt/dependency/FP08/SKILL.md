

## Dependencies
- `cut_openings`: Requires `wall_solids` and `door_positions` to produce `walls_with_openings`
- `build_floor_slabs`: Requires `wall_footprints` and `room_boundaries`
- `resolve_door_positions`: Requires `wall_network` or `wall_solids` and `wall_footprints`, `room_boundaries`, `split_axes`
- `publish`: Requires `floor_slabs` and `walls_with_openings` for `complete_model` deliverable; requires `door_positions` for other deliverables
- `floor_slabs`: Requires `build_floor_slabs`
- `walls_with_openings`: Requires `cut_openings`
- `door_positions`: Requires `resolve_door_positions`

## State Transitions
- When `door_positions` and `wall_solids` are available, `cut_openings` produces `walls_with_openings`
- When `floor_slabs` and `walls_with_openings` are confirmed, `publish` accepts `complete_model` deliverable
- If `walls_with_openings` is missing, `resolve_door_positions` causes irreversible failure
- If `walls_with_openings` is missing, `publish` voids the candidate
- If `wall_solids` is missing, `extrude_walls` produces `wall_solids`

## Ordered Decisions
- **resolve_door_positions**: Irreversible failure if `walls_with_openings` not in `available_outputs`
- **publish (floor_slabs)**: Requires `build_floor_slabs` in `episode_completed_operations` for `floor_slabs` delivery
- **publish (door_positions)**: Requires `door_positions` in `available_outputs` for other deliverables
- **wall_solids**: If missing, call `extrude_walls`
- **door_positions**: If missing, call `resolve_door_positions`
- **walls_with_openings**: If missing, call `cut_openings`

## Conditional Dependencies
- If `wall_solids` not in `available_outputs`, call `extrude_walls`
- If `floor_slabs` not in `available_outputs`, call `build_floor_slabs`
- If `door_positions` not in `available_outputs`, call `resolve_door_positions`
- If `walls_with_openings` not in `available_outputs`, call `cut_openings`
