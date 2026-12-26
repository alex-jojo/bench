

## Dependencies
- **cut_openings** requires:
  - `wall_solids` (from `extrude_walls`)
  - `door_positions` (from `resolve_door_positions`)
- **resolve_door_positions** requires:
  - `wall_solids` (from `extrude_walls`) or `wall_network` (from `weld_endpoints`)
- **stitch_sheets** is required if `assembled_plan` is missing from starting_stock
- **split_intersections** requires `wall_axes` (from `extract_wall_axes`)
- **weld_endpoints** requires `split_axes` (from `split_intersections`)
- **build_wall_footprints** requires `wall_network` (from `weld_endpoints`)
- **extrude_walls** requires `wall_footprints` (from `build_wall_footprints`)
- **trace_rooms** requires `wall_network` (from `weld_endpoints`)
- **build_floor_slabs** requires `room_boundaries` (from `trace_rooms`)
- **calibrate_east_sheet** is required if `east_metric` is missing
- **calibrate_west_sheet** is required if `west_metric` is missing

## State Transitions
- **extract_wall_axes** → adds `wall_axes`
- **split_intersections** → adds `split_axes`
- **weld_endpoints** → adds `wall_network`
- **build_wall_footprints** → adds `wall_footprints`
- **extrude_walls** → adds `wall_solids`
- **resolve_door_positions** → adds `door_positions`
- **cut_openings** → adds `walls_with_openings`
- **trace_rooms** → adds `room_boundaries`
- **build_floor_slabs** → adds `floor_slabs`
- **stitch_sheets** → adds `assembled_plan`
- **calibrate_east_sheet** → adds `east_metric`
- **calibrate_west_sheet** → adds `west_metric`

## Ordered Decisions
- **wall_solids** takes precedence over **wall_network** for `cut_openings` and `resolve_door_positions` if both are available
- **split_intersections** must precede **weld_endpoints**
- **trace_rooms** must precede **build_floor_slabs**
- **resolve_door_positions** must precede **cut_openings**
- **inspect** should confirm inventory before **publish** if dependencies are unclear
- Processing order must follow dependency chains (e.g., `extract_wall_axes` → `split_intersections` → `weld_endpoints`)

## Selection Constraints
- **calibrate_east_sheet** and **calibrate_west_sheet** are optional if `east_metric`/`west_metric` are in starting_stock
- Repeating completed operations voids the work order
- `publish` is only valid when all dependencies for required_output are confirmed in available_outputs
