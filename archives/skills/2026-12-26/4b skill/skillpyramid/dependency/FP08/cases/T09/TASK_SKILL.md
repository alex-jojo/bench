# Floor-Plan Complete Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Sequential architectural model assembly to deliver a complete model with scheduled door openings, starting from existing assembled plan fragments.

## Possible Strategies
1. **Confirm starting stock**: Use `inspect` to verify `assembled_plan` and `source_sheets` are available.
2. **Extract wall axes**: Use `extract_wall_axes` to define wall boundaries.
3. **Extrude walls**: Use `extrude_walls` to generate full-height wall solids.
4. **Resolve door positions**: Use `resolve_door_positions` to locate openings in model coordinates.
5. **Cut openings**: Use `cut_openings` to modify wall solids with door positions.
6. **Build floor slabs**: Use `build_floor_slabs` with room boundaries and wall footprints.
7. **Publish**: Use `publish` when all required outputs (`floor_slabs`, `walls_with_openings`, `complete_model`) are confirmed.

## Retrieved Lessons
- **Sequential construction workflow**: Follow the order of wall/room processing (extract axes → extrude walls → resolve doors → cut openings → build slabs).
- **Floor slab construction**: Use `wall_network` and `room_boundaries` to generate `floor_slabs`.
- **Door/door opening coordination**: Ensure `door_positions` are resolved before cutting openings in wall solids.

## Execution Checklist
1. **Inspect inventory**: Use `inspect` to confirm `assembled_plan` and `source_sheets` are available.
2. **Extract wall axes**: Run `extract_wall_axes` to generate `wall_axes`.
3. **Extrude walls**: Execute `extrude_walls` to create `wall_solids`.
4. **Resolve door positions**: Apply `resolve_door_positions` to determine `door_positions`.
5. **Cut openings**: Use `cut_openings` to produce `walls_with_openings`.
6. **Build floor slabs**: Run `build_floor_slabs` with `room_boundaries` and `wall_footprints`.
7. **Publish**: Use `publish` only when `floor_slabs`, `walls_with_openings`, and `complete_model` are confirmed in `available_outputs`.

## Cautions
- **Avoid redundant processing**: Skip calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) if `assembled_plan` and `metric_mosaic` are already available.
- **Order dependency**: Ensure `wall_axes` and `wall_network` are available before `build_floor_slabs`.
- **Work unit constraints**: Monitor remaining calls and work units to avoid exceeding limits.
- **Publish validation**: Confirm all required artifacts are present before invoking `publish`.

Current observations and environment feedback always override this skill.