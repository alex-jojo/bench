# Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver `complete_model` by generating `floor_slabs` and `walls_with_openings` from existing wall footprints and door positions, ensuring all required outputs are confirmed before submission.

## Possible Strategies
Leverage existing `wall_footprints` and `door_positions` to generate walls with openings and floor slabs through a sequence of extrusion, cutting, and slab construction, then verify inventory for submission.

## Retrieved Lessons
- **dependency-fp02-r20** ensures `build_floor_slabs` precedes wall-opening fabrication if needed, but existing `wall_footprints` allow direct extrusion.
- **dependency-fp02-r01** confirms `door_positions` must be integrated with wall-opening fabrication through `cut_openings`.
- **dependency-fp02-r16** prioritizes floor slab and wall-opening generation as final steps, ensuring all required artifacts are present before submission.
- **dependency-fp02-r04** verifies `complete_model` inventory requirements by confirming `walls_with_openings` and `floor_slabs` are present.

## Execution Checklist
1. **Extrude walls** from `wall_footprints` to generate `wall_solids` (requires `extrude_walls`).
2. **Cut scheduled openings** in `wall_solids` using `door_positions` to produce `walls_with_openings` (requires `cut_openings`).
3. **Build floor slabs** using `room_boundaries` to generate `floor_slabs` (requires `build_floor_slabs`).
4. **Verify inventory** contains `walls_with_openings` and `floor_slabs` before calling `publish`.

## Cautions
- Avoid reprocessing existing `wall_footprints` or `door_positions` as they are already in starting_stock.
- Ensure `extrude_walls` and `cut_openings` are executed in sequence to produce valid `walls_with_openings`.
- Confirm sufficient `work_units` (12 available) to complete all operations.
- Do not submit before both `floor_slabs` and `walls_with_openings` are confirmed in inventory.

Current observations and environment feedback always override this skill.