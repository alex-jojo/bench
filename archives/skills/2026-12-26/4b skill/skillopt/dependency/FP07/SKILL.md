

If required_output is floor_slabs, then the sequence split_intersections -> weld_endpoints -> build_wall_footprints -> trace_rooms -> build_floor_slabs -> publish must be followed. If required_output is door_positions, then the sequence split_intersections -> weld_endpoints -> build_wall_footprints -> trace_rooms -> resolve_door_positions -> publish must be followed. If required_output is walls_with_openings, then the sequence trace_rooms -> resolve_door_positions -> cut_openings -> publish must be followed.

Publish can only be executed when required_output is present in available_outputs.

If split_axes not in starting_stock, then split_intersections must be executed. If wall_network not in starting_stock, then weld_endpoints must be executed. build_wall_footprints must be executed. trace_rooms must be executed. If required_output is floor_slabs, then build_floor_slabs must be executed. If required_output is door_positions, then resolve_door_positions must be executed. publish must be executed when required_output is in available_outputs.

### Prerequisite Validation Rules
- `resolve_door_positions` can only be called when: `split_intersections` and `weld_endpoints` have completed and produced `split_axes` and `wall_network`
