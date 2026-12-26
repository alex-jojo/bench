

**Dependency Rules**
- `publish` for `complete_model` requires: `floor_slabs` (build_floor_slabs), `walls_with_openings` (extrude_walls → cut_openings), and `assembled_plan` (stitch_sheets)
- `publish` for `walls_with_openings` requires: `wall_solids` (extrude_walls), `door_positions` (resolve_door_positions or starting_stock), and `wall_network` (weld_endpoints)
- `build_floor_slabs` requires: `room_boundaries` (trace_rooms)
- `cut_openings` requires: `wall_solids` (extrude_walls) and `door_positions` (resolve_door_positions or starting_stock)
- `resolve_door_positions` requires: `assembled_plan` and `wall_network` (weld_endpoints)
- `extrude_walls` requires: `wall_network` (weld_endpoints) and `wall_footprints` (build_wall_footprints)
- `trace_rooms` requires: `split_axes` (split_intersections) and `wall_axes` (extract_wall_axes)
- `stitch_sheets` requires: `east_metric` (calibrate_east_sheet) and `west_metric` (calibrate_west_sheet)

**Processing Order Constraints**
1. calibrate_east_sheet → calibrate_west_sheet → stitch_sheets (if east/west metrics missing)
2. extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings
3. extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs
4. stitch_sheets → extract_wall_axes (for assembled_plan dependency)
5. wall_network (weld_endpoints) is prerequisite for both extrude_walls and resolve_door_positions

**Submission Validation Rules**
- `publish` will only succeed if:
  1. All required_output artifacts are present in available_outputs
  2. All dependent artifacts for that output are also present
  3. Processing operations follow the required order
  4. No processing operations are missing according to the task's required_output
  5. `assembled_plan` is present for any deliverable requiring it
  6. `door_positions` is present for walls_with_openings deliverable
  7. `wall_footprints` is present for extrude_walls processing

**Error Prevention Guidelines**
- Always verify required_output dependencies before submission
- Check available_outputs after each processing step
- Ensure all prerequisite operations are completed before dependent operations
- Do not reuse processing operations that have already been executed (they permanently void the candidate)
- `build_floor_slabs` and `cut_openings` consume work_units; skipping them leads to incomplete inventory
- `stitch_sheets` only required if east/west metrics are missing
- `build_wall_footprints` skipped if wall_footprints in starting_stock
