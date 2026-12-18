

## Dependency: door_positions
- Requires: wall_network (from weld_endpoints), room_boundaries (from trace_rooms), split_axes (from split_intersections)
- Only valid when: 'resolve_door_positions' is called after all prerequisites are in available_outputs

## Dependency: floor_slabs
- Requires: room_boundaries (from trace_rooms), assembled_plan (from stitch_sheets or starting_stock), wall_network (from weld_endpoints)
- Only valid when: 'build_floor_slabs' is called after all prerequisites are in available_outputs

## Floor Slabs Rule
If required_output == 'floor_slabs' and 'room_boundaries' in available_outputs:
  - Execute trace_rooms
  - Then execute build_floor_slabs

## Wall Openings Rule
If required_output == 'walls_with_openings' and 'wall_network' in available_outputs:
  - Execute build_wall_footprints
  - Then execute extrude_walls
  - Then execute resolve_door_positions
  - Then execute cut_openings

## Wall Network Rule
If 'wall_axes' in available_outputs and 'split_axes' not in available_outputs:
  - Execute split_intersections
  - Then execute weld_endpoints

## Dependency Rule: walls_with_openings
- **Operation**: cut_openings
- **Inputs**: wall_solids
- **Output**: walls_with_openings
- **Acceptance**: Requires wall_solids from extrude_walls (produced by extrude_walls using wall_axes) and door_positions from resolve_door_positions
- **Condition**: door_positions must exist before cut_openings

## Prerequisite Rule: resolve_door_positions
- **Condition**: wall_network must be present
- **Failure**: If wall_network missing, resolve_door_positions voids candidate
- **Order**: Must execute after weld_endpoints
- **Dependency**: Requires room_boundaries (from trace_rooms) and split_axes (from split_intersections)

## Dependency Rule: wall_solids
- **Operation**: extrude_walls
- **Inputs**: wall_axes
- **Output**: wall_solids
- **Acceptance**: Requires wall_axes from extract_wall_axes (needs assembled_plan from stitch_sheets or starting_stock)
