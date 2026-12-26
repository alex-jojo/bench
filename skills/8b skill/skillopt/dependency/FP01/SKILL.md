

## Ordered Workflow
1. **extract_wall_axes** → **split_intersections** → **weld_endpoints** → **build_wall_footprints** → **extrude_walls** → **resolve_door_positions** → **cut_openings** → **publish
2. **trace_rooms** (after weld_endpoints) → **build_floor_slabs
3. **stitch_sheets** required if east_metric and west_metric are present before extract_wall_axes

## Dependencies
- **build_floor_slabs**: Requires **room_boundaries** (from trace_rooms) and **wall_network** (from weld_endpoints)
- **resolve_door_positions**: Requires **wall_network** (from weld_endpoints) and **split_axes** (from split_intersections)
- **cut_openings**: Requires **wall_solids** (from extrude_walls) and **door_positions** (from resolve_door_positions)
- **publish**: Requires **walls_with_openings** and **floor_slabs** in available_outputs
- **extrude_walls**: Requires **wall_footprints** (from build_wall_footprints) and **wall_network** (from weld_endpoints)
- **build_wall_footprints**: Requires **wall_network** (from weld_endpoints)
- **split_intersections**: Requires **wall_axes** (from extract_wall_axes)
- **weld_endpoints**: Requires **wall_axes** (from extract_wall_axes)
- **trace_rooms**: Requires **wall_network** (from weld_endpoints) and **wall_axes** (from extract_wall_axes)

## Publication Rule
- **Condition**: `available_outputs` must include `required_output` from task parameters
- **Effect**: Only invoke `publish` when task's `required_output` is present in inventory

## Dependency: complete_model
- **Required inputs**: floor_slabs (from build_floor_slabs), walls_with_openings (from cut_openings)
- **Acceptance**: Both inputs must exist in available_outputs before invoking publish
