

Dependencies:
- cut_openings requires wall_axes, split_axes
- build_floor_slabs requires source_sheets, west_metric
- resolve_door_positions requires wall_axes, split_axes, wall_network
- publish requires walls_with_openings, floor_slabs, door_positions

Processing requirements:
- Required tools must be executed before publication
- Missing any required output results in publication_rejected
- Processing steps are irreversible: repeating completed steps or missing required steps voids the candidate

Ordered decisions:
- If wall_axes and split_axes available → cut_openings → walls_with_openings
- If source_sheets and west_metric available → build_floor_slabs → floor_slabs
- If wall_axes, split_axes, wall_network available → resolve_door_positions → door_positions
- If door_positions available → publish

publish can only be called when 'floor_slabs' is in available_outputs and all required artifacts are confirmed
