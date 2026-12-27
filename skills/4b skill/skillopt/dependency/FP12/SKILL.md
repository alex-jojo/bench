

Ordered decisions:
- trace_rooms must complete before build_floor_slabs
- resolve_door_positions must complete before cut_openings
- publish requires: floor_slabs (from build_floor_slabs) and walls_with_openings (from cut_openings)

Dependencies:
- resolve_door_positions → door_positions
- cut_openings → walls_with_openings
- build_floor_slabs → floor_slabs
- build_wall_footprints → extrude_walls
- extract_wall_axes → split_intersections → weld_endpoints → trace_rooms

If required_output == 'walls_with_openings', execute: [build_wall_footprints, extrude_walls, resolve_door_positions, cut_openings, publish]
If required_output == 'floor_slabs', execute: [extract_wall_axes, split_intersections, weld_endpoints, trace_rooms, build_floor_slabs, publish

publish only if all required outputs are in available_outputs and work_units >= 1
