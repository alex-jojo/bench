

## Integrated Dependencies
| Tool | Inputs | Outputs | Constraints |
|------|--------|---------|------------|
| build_wall_footprints | - | wall_footprints | Must precede extrude_walls |
| extract_wall_axes | - | wall_axes | Required for weld_endpoints |
| split_intersections | wall_axes | split_axes | Required for weld_endpoints |
| weld_endpoints | split_axes, wall_axes | wall_network | Required for resolve_door_positions and build_floor_slabs |
| resolve_door_positions | wall_network, split_axes | door_positions | Required for cut_openings |
| extrude_walls | wall_footprints, wall_network | wall_solids | Required for cut_openings and build_floor_slabs |
| cut_openings | wall_solids, door_positions | walls_with_openings | Requires both inputs |
| build_floor_slabs | room_boundaries, wall_solids, wall_network | floor_slabs | Requires trace_rooms completion |
| publish | floor_slabs, walls_with_openings, room_boundaries, door_positions, wall_solids, wall_footprints, assembled_plan | - | Final step with no processing failures |

## Processing Order
1. build_wall_footprints → 2. extract_wall_axes → 3. split_intersections → 4. weld_endpoints → 5. resolve_door_positions → 6. extrude_walls → 7. cut_openings → 8. build_floor_slabs → 9. publish

## Publication Requirements
- All outputs must be in available_outputs
- No invalid operations or repeated processing
- Must include: floor_slabs, walls_with_openings, room_boundaries, door_positions, wall_solids, wall_footprints, and assembled_plan
- Requires trace_rooms completion before build_floor_slabs
- Requires stitch_sheets before calibrate_mosaic

## Conflict Resolution
- Overrode failure group's reversed extrude_walls/cut_openings dependency with success group's validated sequence
- Preserved success group's specific build_floor_slabs requirements (room_boundaries, wall_network) while maintaining dependency on extrude_walls and cut_openings
- Standardized publication requirements to include all explicitly listed outputs
- Maintained correct processing order from success group's dependency chain
- Retained failure group's inventory validation rules about available_outputs and invalid operations
