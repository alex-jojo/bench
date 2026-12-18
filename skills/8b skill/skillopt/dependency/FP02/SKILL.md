

## Publication Rule
`publish` can only be used when `required_output` is in `available_outputs` and no prior processing steps are missing.

## Required Output Dependency
For `walls_with_openings`: must execute `cut_openings` after `extrude_walls` and `resolve_door_positions`.
For `door_positions`: must execute `resolve_door_positions` after `extract_wall_axes`.
For `floor_slabs`: must execute `build_floor_slabs` after `trace_rooms`.
For `complete_model`: must execute `build_floor_slabs` and `cut_openings` before final publish.

## Dependency Rules
| Operation | Inputs | Output | Acceptance |
|----------|--------|--------|------------|
| build_floor_slabs | room_boundaries | floor_slabs | Must be present in available_outputs before publish |
| resolve_door_positions | wall_axes | door_positions | Must be present in available_outputs before publish |
| cut_openings | wall_solids, door_positions | walls_with_openings | Must be present in available_outputs before publish |
| calibrate_mosaic | None | metric_mosaic | Required if missing before extract_wall_axes |

## Conditional Sequence
If `door_positions` is target and `metric_mosaic` is missing: execute `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions`.

## Ordered Decisions
- If `walls_with_openings` is target: execute `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.
- If `floor_slabs` is target: execute `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.
- If `wall_footprints` is missing: execute `build_wall_footprints`.
- If `room_boundaries` is missing: execute `trace_rooms`.

## State Transitions
- `publish` is triggered when `required_output` exists in `available_outputs`.
- `walls_with_openings` requires `cut_openings` as final step.
- `floor_slabs` requires `build_floor_slabs` as final step.
- All dependencies must be validated through inventory checks before execution.
