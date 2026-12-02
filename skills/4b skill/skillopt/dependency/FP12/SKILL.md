

If the required_output is 'door_positions', then call 'resolve_door_positions'.

If the required_output is 'walls_with_openings', then call 'cut_openings'.

If the required_output is 'floor_slabs', then call 'build_floor_slabs'.

Ensure 'resolve_door_positions' is called before 'cut_openings' when both are required.
