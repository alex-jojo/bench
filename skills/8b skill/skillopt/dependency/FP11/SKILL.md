

## Submission Rule: complete_model
- **Required Outputs**: floor_slabs, walls_with_openings, door_positions
- **Precedence**: cut_openings must complete before publish
- **Default**: publication_rejected if any required output is missing

## Dependency Rule: walls_with_openings
- **Operation**: cut_openings
- **Required Inputs**: wall_solids
- **Produced Output**: walls_with_openings
- **Acceptance Condition**: wall_solids must exist before executing cut_openings

## Tool Prerequisite: resolve_door_positions
- **Required Input**: wall_solids
- **Exclusion Condition**: invalid if wall_solids not in available_outputs
- **Quantity Constraint**: exactly 1 occurrence required

## Sequential Workflows
- If `assembled_plan` is missing: `calibrate_west_sheet` → `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`
- `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`
- `publish` requires all of `floor_slabs`, `wall_solids`, `walls_with_openings`, and `door_positions`
