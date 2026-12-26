# Deliver Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates from architectural drawings by constructing a wall network and resolving door placements.

## Possible Strategies
1. **Stitch Fragments**: Register source sheets into an assembled plan using `stitch_sheets`.
2. **Extract Wall Axes**: Derive wall axes from the assembled plan via `extract_wall_axes`.
3. **Split Intersections**: Break axes at crossings with `split_intersections`.
4. **Form Wall Network**: Join endpoints into a network using `weld_endpoints`.
5. **Resolve Positions**: Locate door openings in model coordinates with `resolve_door_positions`.
6. **Publish Output**: Export the final `door_positions` artifact.

## Retrieved Lessons
- **Wall Network Dependency**: `resolve_door_positions` requires `wall_network` (from `weld_endpoints`) as a prerequisite (dependency-fp01-r01).
- **Sequential Processing**: Wall axes must be split and welded before resolving door positions (dependency-fp01-r13).
- **Fragment Alignment**: Source sheets must be stitched into an assembled plan before wall processing (hierarchical-model-completion-workflow).

## Execution Checklist
- **Confirm Input**: Ensure `source_sheets` is available in starting_stock.
- **Stitch Sheets**: Use `stitch_sheets` to create `assembled_plan` (required for wall axis extraction).
- **Extract Axes**: Run `extract_wall_axes` on `assembled_plan` to generate `wall_axes`.
- **Split Axes**: Apply `split_intersections` to `wall_axes` for `split_axes`.
- **Weld Endpoints**: Use `weld_endpoints` on `split_axes` to produce `wall_network`.
- **Resolve Doors**: Execute `resolve_door_positions` with `wall_network` to obtain `door_positions`.
- **Publish Output**: Call `publish` only when `door_positions` is confirmed in inventory.

## Cautions
- **Missing Fragments**: If `source_sheets` are incomplete, stitching will fail, halting subsequent steps.
- **Invalid Order**: Skipping `stitch_sheets` or `weld_endpoints` will prevent `resolve_door_positions` from succeeding.
- **Resource Limits**: Monitor remaining calls (14 available) and work units (12) to avoid exceeding limits during sequential steps.
- **No Reuse**: All steps must be executed from scratch; prior outputs cannot be reused due to single-use processing rules.

Current observations and environment feedback always override this skill.