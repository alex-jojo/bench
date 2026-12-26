

## Processing Prerequisite Rule

Processing operations require specific inputs:
- resolve_door_positions requires wall_solids
- cut_openings requires wall_solids (from extrude_walls) and door_positions
- build_floor_slabs requires room_boundaries (from trace_rooms)
- extrude_walls requires wall_footprints
- trace_rooms requires assembled_plan and wall_network
- weld_endpoints requires split_axes and wall_axes
- stitch_sheets requires assembled_plan, east_metric, and west_metric
- split_intersections requires wall_axes
- extract_wall_axes requires assembled_plan

## Execution Order Constraint

Dependencies must be satisfied in execution order:
1. extrude_walls → cut_openings (wall_solids required for cut_openings)
2. trace_rooms → build_floor_slabs (room_boundaries required for floor_slabs)
3. resolve_door_positions → cut_openings (door_positions required for cut_openings)
4. wall_footprints → extrude_walls (input for wall_solids generation)
5. extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions
6. assembled_plan → trace_rooms → build_floor_slabs
7. If assembled_plan missing: stitch_sheets must precede extract_wall_axes

## Submission Dependency Rule

**publish** requires the work order's required_output to be explicitly present in available_outputs. This necessitates:
- For door_positions: execute resolve_door_positions (requires wall_solids)
- For walls_with_openings: execute cut_openings (requires wall_solids and door_positions)
- For floor_slabs: execute build_floor_slabs (requires room_boundaries)
- For complete_model: ensure both floor_slabs and walls_with_openings are present

## Conditional Prerequisites

- stitch_sheets required if assembled_plan not in starting_stock
- split_intersections required if split_axes not in starting_stock
- calibrate_east/west_sheet required if east/west_metric missing before stitch_sheets
- extract_wall_axes requires confirmed assembled_plan
- publish only valid when required_output is in available_outputs
