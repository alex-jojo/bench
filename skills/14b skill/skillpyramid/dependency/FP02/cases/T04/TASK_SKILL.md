# Wall Opening Fabrication (Shared Atomic Core)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by executing a sequence of operations that extrude walls, resolve door positions, and cut openings, assuming wall_network and assembled_plan are already available in the starting stock.

## Possible Strategies
1. Use `build_wall_footprints` to create wall base geometry from the existing `wall_network`.
2. Extrude walls to full height using `extrude_walls`, producing `wall_solids`.
3. Resolve door positions in model coordinates using `resolve_door_positions`.
4. Cut openings into the wall solids using `cut_openings` to produce the final `walls_with_openings`.
5. Confirm all required outputs are in inventory before submitting via `publish`.

## Retrieved Lessons
- **generate-walls-with-openings**: Demonstrates dependency on `wall_solids` and `door_positions` for final output. Requires these artifacts to be available before executing `cut_openings`.
- **dependency-fp02-r06**: Highlights the importance of ensuring `wall_network` is processed before generating wall footprints, and that `resolve_door_positions` must precede `cut_openings`.
- **dependency-fp02-r17**: Emphasizes the need to confirm `walls_with_openings` is in inventory before publication, and that alternative sequences (e.g., recalibrating sheets) are not required when starting stock includes `assembled_plan` and `metric_mosaic`.

## Execution Checklist
1. **Confirm `wall_footprints` availability**: If missing, execute `build_wall_footprints` using the existing `wall_network` from starting stock.
2. **Generate `wall_solids`**: Run `extrude_walls` on `wall_footprints` to create full-height wall solids.
3. **Resolve door positions**: Execute `resolve_door_positions` to determine model coordinates for openings.
4. **Cut openings**: Use `cut_openings` on `wall_solids` and `door_positions` to produce `walls_with_openings`.
5. **Verify inventory**: Use `inspect` to confirm `walls_with_openings` is present in inventory.
6. **Publish deliverable**: Only invoke `publish` when all required outputs are confirmed.

## Cautions
- Avoid reusing operations like `build_wall_footprints` or `extrude_walls` if they have already been completed, as this will void the candidate.
- Ensure `resolve_door_positions` is executed before `cut_openings` to avoid invalid input errors.
- Verify that `wall_network` and `assembled_plan` are available in starting stock; if not, additional steps (e.g., `stitch_sheets` or `calibrate_mosaic`) may be required.
- Resource constraints (e.g., `work_units` and `remaining_calls`) must be monitored to avoid exhausting available operations before completing the workflow.

Current observations and environment feedback always override this skill.