# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates from architectural drawings using sequential processing of wall network data.

## Possible Strategies
1. Assemble source_sheets into a unified plan using `stitch_sheets` to create `assembled_plan`.
2. Calibrate east and west fragments separately with `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.
3. Extract wall axes from the assembled plan using `extract_wall_axes` to generate `wall_axes`.
4. Split axes at intersections using `split_intersections` to create `split_axes`.
5. Weld endpoints into a cohesive wall network via `weld_endpoints` to produce `wall_network`.
6. Resolve door positions using the wall network geometry with `resolve_door_positions` to generate `door_positions`.
7. Submit the final output using `publish` once all required artifacts are confirmed.

## Retrieved Lessons
- **Wall Network Prerequisite**: `resolve_door_positions` requires a valid `wall_network` (from `weld_endpoints`) as input, as confirmed by trajectory R01.
- **Openings Dependency**: `resolve_door_positions` can use `walls_with_openings` (from `cut_openings`) or `wall_solids` as alternatives, but this workflow prioritizes wall network geometry.
- **Mandatory Resolution**: `resolve_door_positions` is essential for the deliverable, as its absence directly causes publication rejection (trajectory R15).

## Execution Checklist
- **Step 1**: Use `stitch_sheets` to assemble source_sheets → `assembled_plan` (required for subsequent calibration).
- **Step 2**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric` (ensures metric alignment).
- **Step 3**: Run `extract_wall_axes` on `assembled_plan` → `wall_axes` (foundation for wall network construction).
- **Step 4**: Apply `split_intersections` to `wall_axes` → `split_axes` (prepares axes for endpoint welding).
- **Step 5**: Use `weld_endpoints` on `split_axes` → `wall_network` (critical prerequisite for door position resolution).
- **Step 6**: Invoke `resolve_door_positions` with `wall_network` → `door_positions` (directly produces target output).
- **Step 7**: Call `publish` only after confirming `door_positions` is in `available_outputs` (avoids submission rejection).

## Cautions
- **Missing Wall Network**: If `wall_network` is absent, `resolve_door_positions` will fail. Ensure all prior steps (axes extraction, splitting, welding) are completed.
- **Calibration Dependency**: Skipping `calibrate_east_sheet`/`calibrate_west_sheet` may misalign fragments, invalidating subsequent geometry.
- **Single-Use Tools**: Tools like `weld_endpoints` and `resolve_door_positions` are single-use. Reusing them after completion will void the workflow.
- **Inventory Validation**: Always inspect `available_outputs` before proceeding to confirm intermediate results (use `inspect` tool as needed).

Current observations and environment feedback always override this skill.