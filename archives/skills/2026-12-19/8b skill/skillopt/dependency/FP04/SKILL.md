

## Required Output Generation

- **floor_slabs** must be produced by `build_floor_slabs` before `publish`
- **door_positions** must be produced by `resolve_door_positions` before `publish`
- **walls_with_openings** must be produced by `cut_openings` before `publish`
- **metric_mosaic** must be produced by `calibrate_mosaic` before `publish`

## Dependencies
- **cut_openings**: Requires `door_positions` (from `resolve_door_positions`) and `wall_solids` (from `extrude_walls`) as inputs. Produces `walls_with_openings`. Acceptance condition: both inputs must exist in inventory.
- **build_floor_slabs**: Requires `room_boundaries` (from `trace_rooms`) as input. Produces `floor_slabs`. Acceptance condition: input must exist in inventory.
- **resolve_door_positions**: Requires `door_positions` and `wall_network` (from `weld_endpoints`) as inputs. Produces `door_positions`. Acceptance condition: both inputs must exist in inventory.
- **calibrate_mosaic**: Required for `door_positions` if `wall_axes` not in starting_stock.

## Processing Order
- **walls_with_openings**: `extrude_walls` (wall_footprints) → `resolve_door_positions` (wall_solids) → `cut_openings` (door_positions, wall_solids) → `publish`
- **floor_slabs path**: `weld_endpoints` → `trace_rooms` → `build_floor_slabs`
- **door_positions path**: `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions`
- **complete_model**: `build_floor_slabs` (floor_slabs) → `build_wall_footprints` (if wall_footprints not available) → `extrude_walls` (wall_solids) → `resolve_door_positions` (wall_solids) → `cut_openings` (door_positions, wall_solids) → `publish`

## State Transitions
- `weld_endpoints` adds wall_network
- `trace_rooms` adds room_boundaries
- `build_floor_slabs` adds floor_slabs
- `resolve_door_positions` adds door_positions
- `publish` ends the order when required_output is confirmed

## Submission Rule
- `publish` is valid only when:
  1. All required outputs (`walls_with_openings`, `floor_slabs`, `metric_mosaic`) are in available_outputs
  2. Required_output is explicitly specified before submission
  3. Submission_tool matches the required_output's production tool
  4. All tool-specific input prerequisites are satisfied

## Optional Step
- `build_wall_footprints` is skipped if wall_footprints is in starting_stock
