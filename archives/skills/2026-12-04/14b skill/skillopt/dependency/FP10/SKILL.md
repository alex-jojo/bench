

## Critical Output Validation
Always use the `inspect` tool before publishing to confirm the required output is in available_outputs. Publication must only occur when the target deliverable is explicitly listed in the confirmed inventory.

## Processing Dependency Rules
For floor_slabs: Complete `trace_rooms` and `weld_endpoints` before executing `build_floor_slabs`.
For door_positions: Execute `resolve_door_positions` after `split_intersections` and `weld_endpoints`.
For walls_with_openings: Run `extrude_walls` to produce wall_solids, then execute `cut_openings`.
Processing Order Awareness: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `extrude_walls` → `cut_openings` for complete models.

## Deliverable Dependency Check
Before executing a processing step, verify that its inputs are present in `available_outputs`. For deliverables like `walls_with_openings`, ensure `cut_openings` is executed after `extrude_walls`. Maintain a mapping of deliverables to their required components (e.g., `complete_model` requires both `floor_slabs` and `walls_with_openings`).

## Target-Specific Optimization
Only perform steps necessary for the target output. Skip wall-related operations when the deliverable is exclusively floor slabs. Avoid non-essential processing like `build_floor_slabs` if floor components are not required.
