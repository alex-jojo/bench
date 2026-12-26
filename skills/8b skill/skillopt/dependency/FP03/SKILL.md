

## Required Output Dependencies
- `floor_slabs` requires `room_boundaries` (from `trace_rooms`) and `build_floor_slabs`
- `walls_with_openings` requires `wall_solids` (from `extrude_walls`), `door_positions` (from `resolve_door_positions`), and `build_wall_footprints`
- `door_positions` requires `resolve_door_positions` execution
- `calibrate_west_sheet` requires `east_metric` and `source_sheets` to produce `west_metric`
- `stitch_sheets` requires `east_metric`, `source_sheets`, and `west_metric` to produce `assembled_plan`
- `extract_wall_axes` requires `assembled_plan` to produce `wall_axes`
- `split_intersections` requires `wall_axes` to produce `split_axes`
- `weld_endpoints` requires `split_axes` and `wall_axes` to produce `wall_network`
- `trace_rooms` requires `wall_network` to produce `room_boundaries`
- `resolve_door_positions` requires `room_boundaries` to produce `door_positions`
- `build_floor_slabs` requires `room_boundaries` to produce `floor_slabs`
- `cut_openings` requires `walls_solids`, `door_positions`, and `build_wall_footprints` to produce `walls_with_openings`

## Output Precedence Rules
- `floor_slabs` must be present before `walls_with_openings`
- `wall_solids` must be present before `walls_with_openings`
- `door_positions` must be present before `cut_openings`
- `room_boundaries` must be present before `build_floor_slabs`
- `resolve_door_positions` must be executed before `cut_openings`
- `assembled_plan` must be present before `extract_wall_axes`

## Operation Validity
- `build_floor_slabs` produces `floor_slabs`
- `cut_openings` produces `walls_with_openings`
- `resolve_door_positions` produces `door_positions`
- `build_wall_footprints` is invalid for `floor_slabs` requirements but valid for `walls_with_openings`

## Conditional Execution
- If `required_output` is `floor_slabs` and `room_boundaries` and `wall_network` are in `available_outputs`, then execute `build_floor_slabs` to produce `floor_slabs`
- If `required_output` is `door_positions` and `room_boundaries` and `wall_network` are in `available_outputs`, then execute `resolve_door_positions` to produce `door_positions`
- If `required_output` is `walls_with_openings` and `walls_solids` and `door_positions` are in `available_outputs`, then execute `cut_openings` to produce `walls_with_openings`
