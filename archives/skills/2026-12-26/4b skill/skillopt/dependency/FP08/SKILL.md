

Ordered decisions: build_floor_slabs -> extrude_walls -> resolve_door_positions -> cut_openings -> publish. These steps must be executed in sequence with available_outputs containing floor_slabs, wall_solids, door_positions, walls_with_openings before publication.

## Rule: Required Outputs for Publication
If the requested deliverable requires 'floor_slabs', 'wall_solids', 'door_positions', and 'wall_network', then publication is only allowed when all these outputs are present in available_outputs.

## Rule: Prerequisites for resolve_door_positions
The action 'resolve_door_positions' can only be executed if 'wall_axes' and 'split_axes' are in available_outputs. Otherwise, the candidate is voided.

## Rule: Prerequisites for door_positions
If required_output is 'door_positions', then 'resolve_door_positions' must be executed, requiring 'wall_solids' and 'metric_mosaic' to be in available_outputs.

Dependencies: publish requires all artifacts in available_outputs. split_intersections and weld_endpoints are required when starting_stock lacks 'wall_network'.

If required_output is 'floor_slabs', then 'build_floor_slabs' must be executed, requiring 'room_boundaries' and 'wall_footprints' to be in available_outputs.
