

## Required Outputs
- `complete_model` requires: `floor_slabs` (from `build_floor_slabs`) AND `room_boundaries` (from `trace_rooms`) AND `walls_with_openings` (from `cut_openings`) AND `assembled_plan` (from `stitch_sheets`)
- `walls_with_openings` requires: `wall_solids` (from `extrude_walls`) AND `door_positions` (from `resolve_door_positions` or starting_stock)

## Publication Rule
`publish` requires: 1) exact `required_output` match in `available_outputs`, 2) all prerequisite outputs present, 3) work_units ≥ 1

## Tool Dependency Rule
- `resolve_door_positions` → `door_positions`
- `build_floor_slabs` → `floor_slabs`
- `cut_openings` → `walls_with_openings`
- `trace_rooms` → `room_boundaries`
- `stitch_sheets` → `assembled_plan`

## Prerequisite Chain
1. `split_intersections` (wall_axes) → `weld_endpoints` (wall_network) → `build_wall_footprints` (wall_solids) → `trace_rooms` (room_boundaries) → `build_floor_slabs` (floor_slabs) → `cut_openings` (walls_with_openings)
2. `extract_wall_axes` (wall_axes) → `split_intersections` (split_axes) → `weld_endpoints` (wall_network) → `build_wall_footprints` (wall_solids) → `trace_rooms` (room_boundaries) → `build_floor_slabs` (floor_slabs) → `cut_openings` (walls_with_openings)

## Invalid Operation
`trace_rooms` is prohibited when `walls_with_openings` is the target

## Calibration Requirement
- If `west_metric` is absent: `calibrate_west_sheet` is required
- If `west_metric` is present: `calibrate_west_sheet` must precede `stitch_sheets`

## Publication Condition
`publish` only valid when all required_outputs are in available_outputs and work_units ≥ 1

## Dependencies
- `resolve_door_positions` requires: `wall_network` (from `weld_endpoints`)
- `weld_endpoints` requires: `split_axes` (from `split_intersections`) AND `wall_axes` (from `extract_wall_axes`)
- `split_intersections` requires: `wall_axes` (from `extract_wall_axes`)
- `extract_wall_axes` requires: `assembled_plan` (from `stitch_sheets`)
- `stitch_sheets` requires: `east_metric` (from `calibrate_east_sheet`) AND `west_metric` (from `calibrate_west_sheet`)
- `calibrate_west_sheet` is required only if `west_metric` is absent

## State Transition: publish
- **Trigger**: When `floor_slabs`, `room_boundaries`, `walls_with_openings`, and `assembled_plan` are in `available_outputs`
- **Effect**: Ends work_order_ended = true, confirms task_success = true
