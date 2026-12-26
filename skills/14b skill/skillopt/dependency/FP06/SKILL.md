

**Submission Dependency Rules**

1. `publish` requires:
   - For deliverable `complete_model`: `floor_slabs` (from `build_floor_slabs`) and `walls_with_openings` (from `cut_openings`) must be in available_outputs
   - For deliverable `walls_with_openings`: `walls_with_openings` (from `cut_openings`) must be in available_outputs
   - For deliverable `door_positions`: `door_positions` (from `resolve_door_positions`) must be in available_outputs

2. `cut_openings` is required to produce `walls_with_openings` for any deliverable needing it
3. `build_floor_slabs` is required to produce `floor_slabs` for `complete_model` deliverables

**Processing Dependency Rules**

1. `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`) and `wall_network` (from `weld_endpoints` or starting_stock)
2. `resolve_door_positions` requires `wall_solids` (from `extrude_walls`) to produce `door_positions`
3. `cut_openings` requires:
   - `wall_solids` (from `extrude_walls`)
   - `door_positions` (from `resolve_door_positions` or starting_stock)
   - `extrude_walls` must precede `cut_openings`
4. `trace_rooms` requires `wall_network` (from `weld_endpoints` or starting_stock)

**Ordered Processing Rules**

1. `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `cut_openings`
2. `weld_endpoints` must precede `extrude_walls` and `resolve_door_positions`
3. `trace_rooms` must precede `build_floor_slabs`
4. `extrude_walls` requires `wall_footprints` (from `build_wall_footprints`)
5. `resolve_door_positions` must precede `cut_openings`
6. `build_wall_footprints` requires no inputs

**State Transitions**

- `split_intersections` → adds `split_axes`
- `weld_endpoints` → adds `wall_network`
- `resolve_door_positions` → adds `door_positions`
- `extrude_walls` → converts `wall_footprints` to `wall_solids`
- `trace_rooms` → produces `room_boundaries`
- `build_floor_slabs` → produces `floor_slabs`
- `cut_openings` → produces `walls_with_openings`
