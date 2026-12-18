

## Publish Rule
- **Condition**: `required_output` (either `floor_slabs` or `door_positions`) must be in `available_outputs`
- **Effect**: `publish` can be executed
- **Failure**: Missing output voids the candidate

## Floor Slabs Dependency
- **Condition**: `room_boundaries` (from `trace_rooms`) and `wall_network` (from `weld_endpoints`) must be in `available_outputs`
- **Effect**: `build_floor_slabs` can be executed
- **Failure**: Missing inputs voids the candidate

## Cut Openings Dependency
- **Condition**: `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) must be in `available_outputs`
- **Effect**: `cut_openings` can be executed
- **Failure**: Missing either input voids the candidate

## Door Positions Check
- **Condition**: `door_positions` is not in `starting_stock`
- **Effect**: `resolve_door_positions` must be called before `cut_openings`
- **Failure**: Skipping this voids the candidate

## Dependency Order
1. `trace_rooms` → `build_floor_slabs`
2. `split_intersections` → `resolve_door_positions`
3. `build_wall_footprints` → `extrude_walls`
4. `resolve_door_positions` → `cut_openings`
5. All prerequisites must complete before dependent operations

## Ordered Decisions
1. `extract_wall_axes` must precede `weld_endpoints`
2. `weld_endpoints` must precede `build_wall_footprints`
3. `build_wall_footprints` must precede `extrude_walls`
4. `extrude_walls` must precede `cut_openings`
5. `cut_openings` must precede `walls_with_openings`

## Required Output Validation
- **floor_slabs**: Must execute `build_floor_slabs` before `publish` when required_output is 'floor_slabs'.
- **door_positions**: Must execute `resolve_door_positions` before `publish` when required_output is 'door_positions'.
- **walls_with_openings**: Must execute `cut_openings` before `publish` when required_output is 'walls_with_openings'.
- **Tool Selection**: Use `build_floor_slabs` only for 'floor_slabs' tasks, not for 'door_positions' tasks.

## State Transitions
- `publish` requires `walls_with_openings` and `door_positions` in inventory before execution.
- `complete_model` requires both `floor_slabs` and `walls_with_openings` in inventory.
