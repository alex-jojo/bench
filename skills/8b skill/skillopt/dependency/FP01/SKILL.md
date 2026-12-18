

## Required Output Generation

- To produce **floor_slabs**, use `build_floor_slabs` when `assembled_plan` and `wall_network` are available.
- To produce **door_positions**, use `resolve_door_positions` when `wall_solids` and `split_axes` are available.
- To produce **walls_with_openings**, use `cut_openings` when `wall_solids` and `door_positions` are available.

## Publication Constraint

- Use `publish` only when the exact output in `required_output` is present in `available_outputs` and all prerequisite operations have completed successfully.

## Publication Requirements
- To use `publish` for deliverable `complete_model`: `floor_slabs` and `walls_with_openings` must be in `available_outputs`
- To use `publish` for deliverable `walls_with_openings`: `walls_with_openings` must be in `available_outputs`
- To use `publish` for deliverable `floor_slabs`: `floor_slabs` must be in `available_outputs`

## Required Output Dependencies
- `walls_with_openings` requires `extrude_walls` and `cut_openings`
- `door_positions` requires `resolve_door_positions`
- `floor_slabs` requires `build_floor_slabs`
- `complete_model` requires `build_floor_slabs` and `walls_with_openings`

## Operation Dependencies
- `cut_openings` requires: `door_positions` (from `resolve_door_positions`) and `wall_solids` (from `extrude_walls`) as inputs
- `extrude_walls` requires: `wall_footprints` (from `build_wall_footprints`) and `wall_network` (from `weld_endpoints`) as inputs
- `resolve_door_positions` requires: `wall_solids` (from `extrude_walls`) and `split_axes` (from `split_intersections`) as inputs
- `build_floor_slabs` requires: `room_boundaries` (from `trace_rooms`) as input

## Processing Order
1. `calibrate_east_sheet`/`calibrate_west_sheet` → 2. `stitch_sheets` → 3. `extract_wall_axes` → 4. `split_intersections` → 5. `weld_endpoints` → 6. `extrude_walls` → 7. `cut_openings` → 8. `resolve_door_positions` → 9. `build_floor_slabs`

## Dependency Chain: floor_slabs
- weld_endpoints (produces wall_network) must precede trace_rooms (produces room_boundaries)
- trace_rooms must precede build_floor_slabs (produces floor_slabs)
- floor_slabs must be present before publish

## Dependency Chain: door_positions
- split_intersections (produces split_axes) must precede weld_endpoints (produces wall_network)
- weld_endpoints must precede resolve_door_positions (produces door_positions)
- door_positions must be present before publish

## Dependency Chain: walls_with_openings
- build_wall_footprints (produces wall_footprints) must precede extrude_walls (produces wall_solids)
- extrude_walls must precede resolve_door_positions (produces door_positions)
- resolve_door_positions must precede cut_openings (produces walls_with_openings)
- walls_with_openings must be present before publish

## Publish Condition
- publish is valid only when required_output is in available_outputs, all prerequisite operations have completed successfully, and work_units ≥ 0

## Wall Model Workflow
If required_output == 'walls_with_openings' and 'assembled_plan' in available_outputs:
1. split_intersections (requires 'assembled_plan') → produces 'split_axes'
2. weld_endpoints (requires 'split_axes', 'wall_axes') → produces 'wall_network'
3. build_wall_footprints (requires 'wall_network') → produces 'wall_footprints'
4. extrude_walls (requires 'wall_footprints') → produces 'wall_solids'
5. resolve_door_positions (requires 'wall_solids') → produces 'door_positions'
6. cut_openings (requires 'wall_solids', 'door_positions') → produces 'walls_with_openings'
7. publish (requires 'walls_with_openings')

## Floor Slab Workflow
If required_output == 'floor_slabs' and 'source_sheets' in available_outputs:
1. stitch_sheets (requires 'source_sheets') → produces 'assembled_plan'
2. extract_wall_axes (requires 'assembled_plan') → produces 'wall_axes'
3. split_intersections (requires 'wall_axes') → produces 'split_axes'
4. weld_endpoints (requires 'split_axes') → produces 'wall_network'
5. trace_rooms (requires 'wall_network') → produces 'room_boundaries'
6. build_floor_slabs (requires 'room_boundaries') → produces 'floor_slabs'
7. publish (requires 'floor_slabs')

## Publication Rule
When all required_output artifacts are in available_outputs, work_units ≥ 0, and all prerequisite operations have completed successfully:
- Use 'publish' tool to submit deliverable
- Consumes 0 work units
- Ends work order

## Resource Consumption
Each processing tool (split_intersections, weld_endpoints, build_wall_footprints, extrude_walls, resolve_door_positions, cut_openings, build_floor_slabs) consumes exactly 1 work unit and produces 1 output

## Dependencies for complete_model
- **extrude_walls** requires wall_footprints (starting_stock) → produces wall_solids (step 1)
- **resolve_door_positions** requires wall_solids (step 1) → produces door_positions (step 2)
- **cut_openings** requires door_positions (step 2) → produces walls_with_openings (step 3)
- **trace_rooms** requires wall_network (starting_stock) → produces room_boundaries (step 4)
- **build_floor_slabs** requires room_boundaries (step 4) → produces floor_slabs (step 5)
- **publish** requires floor_slabs (step 5), walls_with_openings (step 3), room_boundaries (step 4)

## Dependencies for door_positions
- **calibrate_west_sheet** requires east_metric (starting_stock) → produces west_metric (step 1)
- **stitch_sheets** requires east_metric (starting_stock), west_metric (step 1) → produces assembled_plan (step 2)
- **extract_wall_axes** requires assembled_plan (step 2) → produces wall_axes (step 3)
- **split_intersections** requires wall_axes (step 3) → produces split_axes (step 4)
- **weld_endpoints** requires split_axes (step 4) → produces wall_network (step 5)
- **resolve_door_positions** requires wall_network (step 5) → produces door_positions (step 6)
- **publish** requires door_positions (step 6), assembled_plan (step 2), wall_network (step 5)
