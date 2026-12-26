# Wall-Opening Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structural-modeling task to deliver `walls_with_openings` by assembling wall geometry, extruding to full height, and cutting scheduled openings using calibrated plan metrics.

## Possible Strategies
1. Construct wall footprints from plan data
2. Extrude to full-height wall solids
3. Resolve door positions using model coordinates
4. Cut openings into wall solids
5. Confirm deliverable completeness before submission

## Retrieved Lessons
- **wall-component-assembly-sequence**: Confirms the procedural pattern of wall generation and modification (build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings).
- **dependency-fp10-r12**: Highlights that wall_footprints must be explicitly constructed if not in starting_stock, and extrusion is required before cutting.
- **dependency-fp10-r18**: Validates that resolve_door_positions must precede cut_openings to ensure proper alignment of openings.

## Execution Checklist
1. **Verify wall footprint availability**: If `wall_footprints` is not in confirmed inventory, execute `build_wall_footprints` using available plan data (e.g., `wall_axes` from starting_stock).
2. **Generate full-height walls**: Run `extrude_walls` to convert 2D wall data into 3D solids (`wall_solids`). This requires `wall_footprints` as input.
3. **Locate scheduled openings**: Execute `resolve_door_positions` to determine precise model coordinates for openings. This step is mandatory before cutting.
4. **Finalize wall geometry**: Apply `cut_openings` to subtract openings from `wall_solids`, producing the required `walls_with_openings`.
5. **Confirm deliverable completeness**: Use `inspect` to verify all required outputs (`walls_with_openings`, `wall_solids`, `door_positions`) are in confirmed inventory. If valid, execute `publish` to submit the work order.

## Cautions
- Avoid reprocessing completed operations (e.g., `build_wall_footprints` cannot be repeated if already executed).
- Ensure calibration metrics (e.g., `metric_mosaic`, `split_axes`) are available before extrusion to maintain alignment.
- Verify `resolve_door_positions` completes successfully before `cut_openings` to prevent misaligned openings.
- Maintain strict single-use processing discipline: repeating operations with missing inputs voids the candidate.

Current observations and environment feedback always override this skill.