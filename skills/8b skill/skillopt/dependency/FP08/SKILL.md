

## Dependencies
- `build_floor_slabs`: Requires `room_boundaries` (from `trace_rooms` or external source) and `wall_footprints` (from `build_wall_footprints`), produces `floor_slabs`.
- `extrude_walls`: Requires `wall_footprints` and `wall_network` (from `weld_endpoints`), produces `wall_solids`.
- `resolve_door_positions`: Requires `wall_network` and `wall_solids`, produces `door_positions`.
- `cut_openings`: Requires `door_positions` and `wall_solids`, produces `walls_with_openings`.
- `publish`: Requires `floor_slabs`, `wall_solids`, `walls_with_openings`, and `door_positions` in inventory.

## Ordered Decisions
- If required_output == 'floor_slabs': Execute `weld_endpoints` → `build_wall_footprints` → `trace_rooms` (if `room_boundaries` not present) → `build_floor_slabs` → `publish`.
- If required_output == 'door_positions': Execute `calibrate_mosaic` (if `metric_mosaic` not in `starting_stock`) → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` (if `room_boundaries` not present) → `resolve_door_positions` → `publish`.

## State Transitions
- `cut_openings` adds `walls_with_openings` to inventory after `door_positions` and `wall_solids` are present.
- `split_intersections` adds `split_axes` to inventory when `wall_axes` is present.
- `weld_endpoints` adds `wall_network` to inventory after `split_axes` and `wall_axes` are present.
- `publish` ends the order when all required outputs are in inventory. If `room_boundaries` exist, `trace_rooms` is skipped.
