

## Dependency Rules
| Output | Requires | Notes |
|--------|----------|-------|
| floor_slabs | build_floor_slabs | Requires `room_boundaries` from `trace_rooms` (if not in starting_stock) |
| walls_with_openings | cut_openings | Needs `wall_solids` (from `extrude_walls`) and `door_positions` |
| door_positions | resolve_door_positions | Requires `extract_wall_axes`, `split_intersections`, and `weld_endpoints` |
| cut_openings | extrude_walls | Depends on `build_wall_footprints` |
| build_floor_slabs | trace_rooms | Needs `wall_network` from `weld_endpoints` |
| publish | required_output | Valid only if `required_output` in `available_outputs` |

## Workflow Order
1. `stitch_sheets`
2. `extract_wall_axes`
3. `split_intersections`
4. `weld_endpoints`
5. Branch to:
   - `trace_rooms` → `build_floor_slabs` (if `room_boundaries` not in starting_stock)
   - `resolve_door_positions` → `cut_openings` (if `door_positions` not in starting_stock)

## build_floor_slabs requires room_boundaries
- **Condition**: `room_boundaries` in `available_outputs`
- **Effect**: Valid operation
- **Failure**: `candidate_void` if missing

## resolve_door_positions requires wall_axes, split_axes, and weld_endpoints
- **Condition**: All dependencies in `available_outputs`
- **Effect**: Valid operation
- **Failure**: `candidate_void` if missing
