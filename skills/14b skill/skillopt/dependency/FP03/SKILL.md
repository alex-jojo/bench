

## Required Outputs for Publish

- **Door-position table** (door_positions): Requires resolve_door_positions (depends on wall_network and split_axes)
- **Room floors** (floor_slabs): Requires build_floor_slabs (depends on trace_rooms → room_boundaries)
- **Wall model** (walls_with_openings): Requires cut_openings (depends on extrude_walls → wall_solids and resolve_door_positions → door_positions)
- **Complete model**: Requires floor_slabs AND walls_with_openings
- **Metric mosaic**: Requires assembled_plan (from stitch_sheets), east_metric (from calibrate_east_sheet), and west_metric (from calibrate_west_sheet)

Publication fails if any required output is missing from available_outputs.

## Processing Order Constraints

1. **Calibration/Assembly**: stitch_sheets (if assembled_plan missing) → calibrate_east_sheet/calibrate_west_sheet (if metrics missing) → calibrate_mosaic
2. **Wall Geometry**: extract_wall_axes → split_intersections → weld_endpoints → extrude_walls
3. **Structural Elements**: build_wall_footprints (optional) → extrude_walls
4. **Final Modifications**: resolve_door_positions (requires wall_network and split_axes) → cut_openings
5. **Publish**: Only after required output is available in available_outputs
6. **Dependencies**: trace_rooms must precede build_floor_slabs; resolve_door_positions must precede cut_openings; extrude_walls must precede cut_openings; calibrate_west_sheet/east_sheet must precede calibrate_mosaic

## Output Generation Dependencies

- resolve_door_positions → door_positions (requires wall_network and split_axes)
- build_floor_slabs → floor_slabs (requires room_boundaries from trace_rooms)
- cut_openings → walls_with_openings (requires wall_solids from extrude_walls and door_positions from resolve_door_positions)
- stitch_sheets → assembled_plan
- calibrate_east_sheet → east_metric
- calibrate_west_sheet → west_metric
- calibrate_mosaic → metric_mosaic (requires assembled_plan, east_metric, west_metric)

These outputs cannot be inferred and must be explicitly generated.

## Resource Management

- All processing tools consume 1 work unit. publish consumes 0.
- Order fails if: (1) Required steps are skipped, (2) work_units reach 0 before completion, or (3) publish is used before required outputs are available.
- build_wall_footprints is optional if wall_footprints is in starting_stock
- calibrate_east_sheet/west_sheet are optional if respective metrics are in starting_stock
- stitch_sheets is optional if assembled_plan is in starting_stock
