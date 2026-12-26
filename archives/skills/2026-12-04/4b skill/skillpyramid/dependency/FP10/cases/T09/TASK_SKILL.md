# Complete Floor and Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete a floor and wall model by resolving scheduled door openings and validating all required outputs for the deliverable `complete_model`.

## Possible Strategies
1. Confirm the presence of `assembled_plan` from the starting stock.
2. Resolve door positions using `resolve_door_positions` to generate `door_positions`.
3. Process wall footprints and extrude walls to create `wall_solids`.
4. Build floor slabs using `build_floor_slabs` to generate `floor_slabs`.
5. Cut openings in walls using `cut_openings` to produce `walls_with_openings`.
6. Validate all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `door_positions`) before publication.

## Retrieved Lessons
- Use `calibrate_mosaic` to finalize the assembled plan if calibration is required.
- Prioritize resolving door positions before modifying walls to ensure accurate openings.
- Validate all required outputs in the inventory before using `publish`.

## Execution Checklist
1. **Confirm `assembled_plan` is available** in the inventory (from starting stock).
2. **Resolve door positions**:
   - Execute `resolve_door_positions` to generate `door_positions`.
3. **Process walls**:
   - Use `extrude_walls` to create `wall_solids` from `wall_footprints`.
   - Apply `cut_openings` to modify `wall_solids` using `door_positions` to produce `walls_with_openings`.
4. **Build floors**:
   - Run `build_floor_slabs` to generate `floor_slabs`.
5. **Validate outputs**:
   - Ensure `floor_slabs`, `wall_solids`, `walls_with_openings`, and `door_positions` are all confirmed in the inventory.
6. **Publish**:
   - Execute `publish` only when all required artifacts are confirmed.

## Cautions
- Avoid repeating completed operations (e.g., `extrude_walls` after `cut_openings` is invalid).
- Ensure `door_positions` are resolved before modifying walls to prevent misalignment.
- If `floor_slabs` are missing, execute `build_floor_slabs` as it is a required component for `complete_model`.
- Always verify the inventory before publication to avoid voiding the candidate.