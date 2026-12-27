# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Cut scheduled openings in walls after extruding them from source sheets to produce `walls_with_openings`.

## Possible Strategies
1. **Extrude Walls**: Use `extrude_walls` to generate full-height wall solids from source sheets if `wall_solids` are not already available.
2. **Cut Openings**: Apply `cut_openings` to modify walls with scheduled openings, requiring `wall_solids` as input.
3. **Verify Outputs**: Confirm `walls_with_openings` is in `available_outputs` before publishing.

## Retrieved Lessons
- **Extrude Walls**: `extrude_walls` generates `wall_solids` from source sheets (e.g., `source_sheets` in starting stock).
- **Cut Openings**: `cut_openings` produces `walls_with_openings` when applied to `wall_solids`.
- **Sequential Workflow**: Calibration, stitching, and wall network setup (e.g., `weld_endpoints`) are prerequisites for accurate door positioning and cutting.

## Execution Checklist
1. **Inspect Inventory**: Use `inspect` to verify `wall_solids` are available. If missing, proceed to step 2.
2. **Extrude Walls**: If `wall_solids` are absent, run `extrude_walls` using `source_sheets` from starting stock.
3. **Cut Openings**: Execute `cut_openings` on `wall_solids` to generate `walls_with_openings`.
4. **Publish**: Use `publish` only when `walls_with_openings` is confirmed in `available_outputs`.

## Cautions
- **Input Availability**: Ensure `wall_solids` are present before applying `cut_openings`. If missing, `extrude_walls` must be used.
- **Resource Constraints**: Verify sufficient work units (12 available) and calls (14 remaining) for sequential operations.
- **Dependency Checks**: Confirm `door_positions` (from `resolve_door_positions`) are validated if required for opening scheduling.
- **Avoid Repeats**: Do not re-run `extrude_walls` or `cut_openings` if outputs are already confirmed.
- **Publication Criteria**: `publish` is valid only when all artifacts (e.g., `wall_solids`, `door_positions`) are in confirmed inventory.

Current observations and environment feedback always override this skill.