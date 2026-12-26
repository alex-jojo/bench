

Ordered decisions:
- door_positions requires resolve_door_positions (needs wall_axes, split_axes)
- floor_slabs requires build_floor_slabs (needs wall_network, wall_footprints)
- walls_with_openings requires cut_openings (needs wall_solids, split_axes)

If required_output is 'floor_slabs' and starting_stock contains 'wall_network', then call 'build_floor_slabs' after 'trace_rooms' and 'weld_endpoints'.

Publication is allowed only when all required outputs (e.g., 'floor_slabs', 'door_positions', 'complete_model') are in available_outputs and work_order_ended is false.

Tool usage constraints:
- resolve_door_positions: only allowed if walls_with_openings is already present
- build_floor_slabs: only allowed if floor_slabs is not already present
- cut_openings: only allowed if walls_with_openings is not already present
