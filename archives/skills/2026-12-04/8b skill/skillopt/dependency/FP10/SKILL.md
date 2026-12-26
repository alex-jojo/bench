

## Mandatory Step Enforcement
Always perform: extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions → trace_rooms → build_floor_slabs → extrude_walls → cut_openings before publishing

## Output Verification
Before publishing, confirm all required outputs are present in available_outputs. If missing, execute the missing processing step immediately.

## Required Output Mapping
When the required_output is 'floor_slabs', use the build_floor_slabs tool.
When the required_output is 'door_positions', use the resolve_door_positions tool.
When the required_output is 'walls_with_openings', use the cut_openings tool.

## Build foundational components
Execute `build_floor_slabs` and `build_wall_footprints` to create base structural elements. These are prerequisites for wall extrusion and opening operations.
