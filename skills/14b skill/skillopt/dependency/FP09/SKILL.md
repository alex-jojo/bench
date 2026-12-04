

## Submission Verification Rule
Only use the `publish` tool when the inventory contains all artifacts explicitly required by the work order's `required_output` specification.

## Dependency Checks
Always verify starting_stock contents before executing operations. If wall_network is missing, run weld_endpoints first. If room_boundaries are not present, execute trace_rooms to generate them.

## Prerequisite Processing Rules
Always run `extrude_walls` to generate `wall_solids` before executing `cut_openings` operations.

Always run `trace_rooms` to obtain `room_boundaries` before executing `build_floor_slabs`.

## Structural Preparation
Always extract wall axes and create wall networks before resolving door positions or cutting openings. This ensures topological completeness for spatial operations.
