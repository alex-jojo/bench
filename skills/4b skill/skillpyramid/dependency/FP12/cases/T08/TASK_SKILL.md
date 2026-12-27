# Deliver Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room by calibrating fragments, stitching plans, tracing room boundaries, and building slabs.

## Possible Strategies
1. Calibrate east and west fragments to align with the assembled plan.
2. Stitch fragments into a unified plan using `stitch_sheets`.
3. Trace room boundaries to identify enclosed spaces.
4. Build floor slabs using room boundaries and door positions.

## Retrieved Lessons
- **`build_floor_slabs`** (dependency-fp12-r16): Directly produces `floor_slabs` when room boundaries and door positions are available.
- **`calibrate_east_sheet`/`calibrate_west_sheet`** (dependency-fp12-r15): Essential for aligning fragments before stitching.
- **`stitch_sheets`** (dependency-fp12-r19): Required to create a unified plan for room tracing.

## Execution Checklist
1. **Calibrate east fragment** (`calibrate_east_sheet`) to produce `east_metric`.
2. **Calibrate west fragment** (`calibrate_west_sheet`) to produce `west_metric`.
3. **Stitch sheets** (`stitch_sheets`) to create `assembled_plan`.
4. **Trace rooms** (`trace_rooms`) to extract `room_boundaries`.
5. **Resolve door positions** (`resolve_door_positions`) using `wall_axes`, `room_boundaries`, and `wall_network` to generate `door_positions`.
6. **Build floor slabs** (`build_floor_slabs`) with `door_positions` and `room_boundaries` to produce `floor_slabs`.
7. **Publish** (`publish`) after confirming `floor_slabs` is in `available_outputs`.

## Cautions
- Ensure `calibrate_east_sheet` and `calibrate_west_sheet` are completed before stitching.
- Verify `room_boundaries` and `door_positions` are available before building slabs.
- Do not repeat processing steps; each tool is single-use.
- `publish` is only valid when all required outputs (`floor_slabs`, `door_positions`) are confirmed.