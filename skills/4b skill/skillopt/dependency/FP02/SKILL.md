

The required_output must be present in available_outputs at submission. Missing required_output permanently voids the candidate and ends the order.

If the required_output is not present in the produces field of any tool, then publication is rejected.

If required_output is 'floor_slabs', then build_floor_slabs must be executed before publication.

If required_output is 'door_positions', then resolve_door_positions must be executed before publication.

If required_output is 'walls_with_openings', then cut_openings must be executed before publication.

resolve_door_positions must be executed before cut_openings
