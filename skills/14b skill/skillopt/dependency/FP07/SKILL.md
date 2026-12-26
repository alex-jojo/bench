

**Submission Dependency Rules**

- `publish` requires `available_outputs` to contain the exact value of `required_output` from the work order
- For `complete_model`: requires `floor_slabs` (produced by `build_floor_slabs`)
- For `walls_with_openings`: requires `walls_with_openings` (produced by `cut_openings`)
- For `door_positions`: requires `door_positions` (produced by `resolve_door_positions`)

**Critical Dependencies**

- `resolve_door_positions` requires `[wall_footprints]` (from `build_wall_footprints`) and `[wall_network]` (from `weld_endpoints`)
- `build_floor_slabs` requires `[room_boundaries]` (from `trace_rooms`) and `[wall_footprints]` (from `build_wall_footprints`)
- `cut_openings` requires `[door_positions]` (from `resolve_door_positions`) and `[wall_solids]` (from `extrude_walls` or starting_stock)
- `build_wall_footprints` requires `[wall_network]` (from `weld_endpoints`) and `[wall_axes]` (from `extract_wall_axes`/`split_intersections`)
- `trace_rooms` requires `[wall_footprints]` to produce `[room_boundaries]`
- `publish` requires `[floor_slabs]` when target is `floor_slabs`
- `publish` requires `[walls_with_openings]` when target is `complete_model`

**Inventory Validation Rule**

The `available_outputs` list defines the complete current inventory. Submission will fail if required_output is not explicitly present in this list, even if logically derivable from other outputs.

**State Transitions**

- `stitch_sheets` adds `assembled_plan` to inventory if missing from starting_stock
- `extrude_walls` must be executed if `wall_solids` is missing from starting_stock (required for cut_openings)
- `trace_rooms` produces `room_boundaries` which enables both `resolve_door_positions` and `build_floor_slabs`
