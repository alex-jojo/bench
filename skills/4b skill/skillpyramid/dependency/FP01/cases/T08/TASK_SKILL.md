# Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room by coordinating calibration, stitching, and construction steps, ensuring the required output `floor_slabs` is in the confirmed inventory.

## Possible Strategies
1. **Inspect inventory** to confirm `floor_slabs` are available. If missing, proceed with calibration, stitching, and construction.
2. **Calibrate east and west fragments** to align drawing fragments in a common frame.
3. **Stitch sheets** to create an assembled plan.
4. **Trace rooms** to identify boundaries and derive room definitions.
5. **Build floor slabs** using room boundaries and wall networks.

## Retrieved Lessons
- **dependency-fp01-r03**: `build_floor_slabs` is critical and must be executed if not already present.
- **dependency-fp01-r10**: Sequencing `extrude_walls`, `resolve_door_positions`, `cut_openings`, and `build_floor_slabs` ensures complete model integration.
- **dependency-fp01-r16**: Coordinates wall modifications (door positions, openings) with floor slab creation.

## Execution Checklist
1. **Inspect** current inventory to confirm `floor_slabs` are available. If not, proceed.
2. **Calibrate east_sheet** if not already calibrated (`east_metric` missing).
3. **Calibrate west_sheet** if not already calibrated (`west_metric` missing).
4. **Stitch sheets** to create `assembled_plan` if not already present.
5. **Trace rooms** to generate `room_boundaries` if not already present.
6. **Build floor slabs** to produce `floor_slabs` for all enclosed rooms.
7. **Publish** only when `floor_slabs` and all required artifacts are confirmed in the inventory.

## Cautions
- Avoid repeating processing steps (e.g., calibrate east/west sheets if already done).
- Ensure calibration and stitching are complete before tracing rooms.
- Verify `room_boundaries` and `wall_network` are present before building floor slabs.
- Do not skip `trace_rooms` or `stitch_sheets` as they are prerequisites for `build_floor_slabs`.
- Publication is only valid when all artifacts (including `floor_slabs`) are confirmed in the inventory.