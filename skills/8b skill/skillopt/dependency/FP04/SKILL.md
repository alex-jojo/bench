

## Dependency Rules
- **cut_openings**: Requires `door_positions` (produced by `resolve_door_positions`) + `wall_solids` (produced by `extrude_walls`), produces `walls_with_openings` (required for `complete_model`)
- **resolve_door_positions**: Requires `wall_solids` (produced by `extrude_walls`), produces `door_positions`
- **build_floor_slabs**: Requires `room_boundaries` (produced by `trace_rooms`) + `wall_solids`

## Execution Priority
1. weld_endpoints → produces wall_network
2. trace_rooms → requires wall_network, produces room_boundaries
3. build_floor_slabs → requires room_boundaries
4. build_wall_footprints → produces wall_footprints
5. extrude_walls → requires wall_footprints, produces wall_solids
6. resolve_door_positions → requires wall_solids
7. cut_openings → requires door_positions and wall_solids
8. publish → requires final output in available_outputs

## Conditional Paths
- If required_output == 'walls_with_openings': execute [extrude_walls, resolve_door_positions, cut_openings, publish]
- If required_output == 'complete_model': execute [build_floor_slabs, build_wall_footprints, extrude_walls, trace_rooms, resolve_door_positions, cut_openings, publish]

## Core Dependencies
- cut_openings: door_positions + wall_solids
- resolve_door_positions: wall_solids
- extrude_walls: wall_footprints
- trace_rooms: wall_network
- publish: required_output ∈ available_outputs

## Publication Rules
- **Condition**: `required_output` must be in `available_outputs`
- **Effect**: `publish` tool only valid when `required_output` is present

## State Transitions
- `publish` requires:
  - `complete_model` → `walls_with_openings` present
  - `door_positions` → `door_positions` present
  - `walls_with_openings` → `walls_with_openings` present
