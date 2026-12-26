

## Required Output Generation

- **door_positions** must be produced by `resolve_door_positions` after `wall_network` is created
- **walls_with_openings** requires `cut_openings` following `wall_solids` creation
- **floor_slabs** depends on `build_floor_slabs` after `room_boundaries` is available

## Dependency: cut_openings
Requires wall_solids to be present before execution. wall_solids is produced by extrude_walls.

## Dependency: resolve_door_positions
Requires wall_solids to be present before execution. wall_solids is produced by extrude_walls.

## Dependency: build_floor_slabs
Requires trace_rooms to be present before execution. trace_rooms is produced by trace_rooms tool.

## State Transition: publish
Requires both walls_with_openings (from cut_openings) and floor_slabs (from build_floor_slabs) in inventory to succeed.

## Dependency Rule: complete_model
- **Operation**: publish
- **Required Inputs**: floor_slabs, walls_with_openings
- **Acceptance Condition**: Both outputs must be present in inventory
- **Failure**: Publication rejected if either component is missing

## Dependency Rule: floor_slabs
When 'floor_slabs' is required and 'wall_network' and 'split_axes' are available:
1. Perform `weld_endpoints` to produce `wall_network`
2. Perform `trace_rooms` to produce `room_boundaries`
3. Perform `build_floor_slabs` to produce `floor_slabs`
4. Perform `publish` when `floor_slabs` is in available_outputs

## Dependency Rule: walls_with_openings
When 'walls_with_openings' is required and 'wall_network' is available:
1. Perform `build_wall_footprints` to produce `wall_footprints`
2. Perform `extrude_walls` to produce `wall_solids`
3. Perform `resolve_door_positions` to produce `door_positions`
4. Perform `cut_openings` to produce `walls_with_openings`
5. Perform `publish` when `walls_with_openings` is in available_outputs

## Publish Rule
When 'required_output' matches an item in available_outputs:
- Validate that all prerequisites for the deliverable are fulfilled
- Execute `publish` to finalize the work order
