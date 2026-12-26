

## Critical Output Dependency Rule
Always identify the **required_output** specified in the work order. Before publishing, ensure you have executed the processing tool that directly produces this output (e.g., `resolve_door_positions` for door_positions, `build_floor_slabs` for floor_slabs). Do not assume outputs are available from starting_stock if they require explicit processing.

## Processing Order Constraints
Never call `cut_openings` without first completing `extrude_walls` and `resolve_door_positions`. These form a dependency chain for wall openings.

## Wall Network Dependency
When wall_footprints are missing, first execute: `extract_wall_axes` → `split_intersections` → `weld_endpoints` to create a valid wall_network foundation.

## Required Processing Pipelines
For deliverables requiring `walls_with_openings`:
1. Ensure `wall_solids` is generated via `extrude_walls`
2. Locate openings via `resolve_door_positions`
3. Execute `cut_openings` after both prerequisites are complete.
