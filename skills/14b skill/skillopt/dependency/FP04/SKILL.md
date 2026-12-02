

## Inventory & Resource Awareness
Always verify available_outputs and starting_stock before executing new steps to avoid redundant processing and preserve work units.

## Dependency Rules
Enforce these processing sequences:
1. `extrude_walls` → `cut_openings` (wall_solids required for openings)
2. `resolve_door_positions` → `wall_solids`/`wall_network` (ensure accurate door placement)
3. `build_floor_slabs` required for deliverables involving room floors

## Critical Submission Validation
Always use the `inspect` tool before publishing to confirm required outputs are in `available_outputs`. Periodic inventory checks are required to validate intermediate outputs are confirmed before proceeding to final deliverables.

## Critical Operation Sequencing
Follow this order for wall-related tasks: `extrude_walls` → `resolve_door_positions` → `cut_openings`. For floor planning: `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.
