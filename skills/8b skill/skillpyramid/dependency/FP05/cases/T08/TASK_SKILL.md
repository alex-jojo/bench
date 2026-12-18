# Floor Slab Delivery Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs for every enclosed room by assembling drawings, tracing rooms, and constructing slabs in the correct sequence.

## Possible Strategies
1. Assemble plan fragments using `stitch_sheets` to create an assembled_plan
2. Extract wall axes with `extract_wall_axes` from the assembled plan
3. Split axes at intersections using `split_intersections`
4. Weld endpoints into a wall network with `weld_endpoints`
5. Build wall footprints from the network using `build_wall_footprints`
6. Trace rooms to identify boundaries with `trace_rooms`
7. Construct floor slabs from room boundaries using `build_floor_slabs`
8. Verify all required outputs are available before publishing

## Retrieved Lessons
- **dependency-fp05-r02**: Requires full sequence from sheet stitching to slab construction
- **floor-plan-model-assembly**: Emphasizes wall network formation before room tracing
- **dependency-fp05-r18**: Confirms room boundaries are critical prerequisite for slabs
- **dependency-fp05-r07**: Validates that trace_rooms must precede build_floor_slabs

## Execution Checklist
1. **Confirm starting stock**: Ensure `source_sheets` is available (already confirmed)
2. **Assemble plan**: Use `stitch_sheets` to create `assembled_plan` (required for calibration)
3. **Extract axes**: Execute `extract_wall_axes` to get `wall_axes`
4. **Split intersections**: Run `split_intersections` to produce `split_axes`
5. **Weld endpoints**: Apply `weld_endpoints` to form `wall_network`
6. **Build footprints**: Use `build_wall_footprints` with `wall_network` input
7. **Trace rooms**: Execute `trace_rooms` to generate `room_boundaries`
8. **Construct slabs**: Run `build_floor_slabs` using `room_boundaries`
9. **Verify inventory**: Confirm `floor_slabs` is in available_outputs
10. **Publish deliverable**: Use `publish` when all requirements are met

## Cautions
- Missing any step (e.g., skipping `stitch_sheets`) will block downstream processing
- Resource limits (12 work units) require efficient sequencing
- Do not reorder steps like `trace_rooms` before `build_wall_footprints`
- Inspect inventory after each operation using `inspect` tool
- Ensure all prerequisites are met before executing each step

Current observations and environment feedback always override this skill.