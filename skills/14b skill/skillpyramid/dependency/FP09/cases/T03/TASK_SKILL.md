# Room Floor Slab Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs (`floor_slabs`) for enclosed rooms using pre-assembled structural data (`assembled_plan`, `wall_network`).

## Possible Strategies
1. Confirm availability of `assembled_plan` and `wall_network` from starting_stock.
2. Use `trace_rooms` to identify room boundaries (`room_boundaries`) from the wall network.
3. Generate `floor_slabs` using `build_floor_slabs` with `room_boundaries` as input.
4. Submit via `publish` once `floor_slabs` is confirmed in inventory.

## Retrieved Lessons
- **dependency-fp09-r11**: Confirmed that `trace_rooms` is required before `build_floor_slabs` to obtain `room_boundaries` (step 4 → 5 in trajectory R11).
- **dependency-fp09-r20**: Validated that `trace_rooms` must follow `wall_network` to identify room boundaries (step 2 → 3 in trajectory R20).
- **model-assembly-structural-workflow**: Emphasized sequential dependencies: `wall_network` → `trace_rooms` → `build_floor_slabs`.

## Execution Checklist
1. **Inspect** to confirm `assembled_plan` and `wall_network` are in inventory (from starting_stock).
2. **Execute `trace_rooms`** to generate `room_boundaries` (required input for `build_floor_slabs`).
3. **Execute `build_floor_slabs`** using `room_boundaries` to produce `floor_slabs`.
4. **Verify** `floor_slabs` is in confirmed inventory.
5. **Publish** when all required artifacts (`floor_slabs`, `assembled_plan`, `room_boundaries`) are present.

## Cautions
- Do not skip `trace_rooms` even if `wall_network` exists; room boundaries must be explicitly derived.
- Ensure `work_units` are sufficient for `build_floor_slabs` (requires 1 unit per room).
- Avoid repeating completed operations (e.g., `stitch_sheets` is redundant if `assembled_plan` is already present).

Current observations and environment feedback always override this skill.