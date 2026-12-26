

## Pre-Submission Validation
Before using the `publish` tool, verify that the required output is present in `available_outputs` and all prerequisite processing steps have been completed.

## Wall Construction with Openings
1. Use `build_wall_footprints` to create initial wall structures
2. Execute `extrude_walls` to generate full-height walls
3. Run `resolve_door_positions` to determine opening locations
4. Apply `cut_openings` to finalize walls with openings

## Room-based Floor Creation
1. Perform `trace_rooms` to identify room boundaries
2. Use `build_floor_slabs` to generate floor slabs based on room boundaries

## Preprocessing Pattern
Always execute `extract_wall_axes`, `split_intersections`, and `weld_endpoints` in sequence to create a valid wall network before task-specific operations.
