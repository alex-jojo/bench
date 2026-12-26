# Room Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for enclosed rooms using a construction workflow that ensures all prerequisites are met before slab generation.

## Possible Strategies
1. Calibrate source sheets to ensure metric alignment.
2. Stitch fragments into an assembled plan.
3. Build wall footprints to define room boundaries.
4. Trace enclosed rooms using wall footprints.
5. Generate floor slabs using traced room boundaries.
6. Submit deliverable only when floor_slabs is confirmed in inventory.

## Retrieved Lessons
- **dependency-fp05-r02**: Room boundaries (`room_boundaries`) are foundational for slab generation. Always verify `trace_rooms` completes before `build_floor_slabs`.
- **dependency-fp05-r07**: Failed submissions in trajectory R07 confirmed that `floor_slabs` must be explicitly generated before `publish` can succeed.
- **dependency-fp05-r12**: Requires sequential dependency: wall geometry preparation → footprints → room boundaries → slabs. Avoid assuming wall network completeness without explicit confirmation.

## Execution Checklist
1. **Calibrate drawing fragments** (if not already in `starting_stock`):
   - Use `calibrate_east_sheet` to produce `east_metric`.
   - Use `calibrate_west_sheet` to produce `west_metric`.
2. **Stitch fragments**:
   - Use `stitch_sheets` to assemble `assembled_plan` from source_sheets.
3. **Build wall footprints**:
   - Use `build_wall_footprints` to generate `wall_footprints` from `assembled_plan`.
4. **Trace enclosed rooms**:
   - Use `trace_rooms` to produce `room_boundaries` from `wall_footprints`.
5. **Generate floor slabs**:
   - Use `build_floor_slabs` to create `floor_slabs` using `room_boundaries`.
6. **Verify deliverable**:
   - Use `inspect` to confirm `floor_slabs` is in available_outputs.
7. **Submit**:
   - Use `publish` only when `floor_slabs` is confirmed and no remaining processing steps are required.

## Cautions
- Avoid redundant calibration: Only calibrate east/west sheets if `east_metric`/`west_metric` are not already in `starting_stock`.
- Do not assume wall network completeness. Verify `wall_footprints` and `room_boundaries` are explicitly generated.
- If `floor_slabs` is already in `starting_stock`, skip to submission step to avoid voiding the candidate.
- Always use `inspect` before reusing prior steps to confirm outputs are available and valid.

Current observations and environment feedback always override this skill.