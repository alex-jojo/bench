

## Core Processing Sequence
Always process wall operations in this order: build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings when creating walls_with_openings.

## Resource Efficiency
Avoid redundant operations by only executing processing steps that directly contribute to the requested deliverable, as repeated or unnecessary processing voids the candidate.

## Floor Slab Workflow
For tasks requiring `floor_slabs`:
1. First create `wall_network` via `weld_endpoints`
2. Identify rooms with `trace_rooms`
3. Generate slabs using `build_floor_slabs`
4. Submit via `publish` when complete

## Critical Verification Rule
Always use the `inspect` tool before publishing to confirm the required_output is explicitly listed in available_outputs. Publication must only occur when the target artifact is confirmed in the inventory.
