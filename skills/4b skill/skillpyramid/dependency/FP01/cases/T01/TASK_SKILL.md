# Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete a floor-plan model by calibrating drawing fragments, stitching plans, and resolving door openings to produce the required deliverable `complete_model`.

## Possible Strategies
1. **Calibrate fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to prepare the east and west fragments for alignment.
2. **Stitch fragments**: Use `stitch_sheets` to register the fragments into a common frame, producing `assembled_plan`.
3. **Build walls and floors**: Use `extrude_walls` to generate `wall_solids`, then `build_floor_slabs` to create `floor_slabs`.
4. **Resolve door positions**: Use `resolve_door_positions` to locate openings in model coordinates.
5. **Cut openings**: Use `cut_openings` to create `walls_with_openings` from `wall_solids`.
6. **Publish**: Use `publish` only when all required outputs are confirmed in the inventory.

## Retrieved Lessons
- **Calibration first**: `calibrate_east_sheet` and `calibrate_west_sheet` must be executed before `stitch_sheets` to ensure alignment (dependency-fp01-r03).
- **Sequential processing**: `extrude_walls` must precede `resolve_door_positions` and `cut_openings` (dependency-fp01-r10).
- **Single-use rule**: Repeating steps like `build_floor_slabs` voids the candidate (dependency-fp01-r03).

## Execution Checklist
1. **Calibrate fragments**:
   - `calibrate_east_sheet` (produces `east_metric`)
   - `calibrate_west_sheet` (produces `west_metric`)
2. **Stitch sheets**:
   - `stitch_sheets` (produces `assembled_plan`)
3. **Build walls and floors**:
   - `extrude_walls` (produces `wall_solids`)
   - `build_floor_slabs` (produces `floor_slabs`)
4. **Resolve door positions**:
   - `resolve_door_positions` (produces `door_positions`)
5. **Cut openings**:
   - `cut_openings` (produces `walls_with_openings`)
6. **Publish**:
   - `publish` (requires `floor_slabs`, `wall_solids`, `door_positions`, `walls_with_openings`, `assembled_plan` in inventory)

## Cautions
- **Avoid repetition**: Do not re-run `build_floor_slabs` or `cut_openings` if already completed.
- **Order dependency**: `stitch_sheets` must follow calibration; `cut_openings` must follow `resolve_door_positions`.
- **Inventory check**: Use `inspect` to verify all required outputs are present before publishing.
- **Resource limits**: Monitor `work_units` and `remaining_calls` to avoid exceeding constraints.

Current observations and environment feedback always override this skill.