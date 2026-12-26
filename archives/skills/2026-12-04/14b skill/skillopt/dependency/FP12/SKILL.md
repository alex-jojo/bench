

## Submission Verification
Always use the `inspect` tool to confirm all required deliverables are in `available_outputs` before publishing. Never assume inventory completeness without explicit verification through inspection.

## Processing Dependencies
Execute `extrude_walls` before `resolve_door_positions` to ensure wall_solids are available as required input for door positioning operations. Similarly, execute `cut_openings` only after `wall_solids` is confirmed in inventory.

## Resource Optimization
Always check starting_stock for pre-existing outputs to avoid redundant processing steps.

## Output-Tool Mapping
`resolve_door_positions` produces `door_positions` (requires `wall_solids`). `build_floor_slabs` produces `floor_slabs` (requires `room_boundaries`). Prioritize these output-generating steps over unrelated operations when deliverables are incomplete.
