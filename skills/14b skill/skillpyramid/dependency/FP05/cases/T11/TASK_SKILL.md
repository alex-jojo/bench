# Room Floor Slab Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs (`floor_slabs`) for enclosed rooms using an assembled plan and calibrated fragments, then publish the deliverable.

## Possible Strategies
1. Use `trace_rooms` to identify room boundaries from the `assembled_plan`
2. Execute `build_floor_slabs` using room boundaries as input
3. Verify `floor_slabs` is present in inventory
4. Submit via `publish` when deliverable is complete

## Retrieved Lessons
- **dependency-fp05-r02**: Confirmed that `trace_rooms` must precede `build_floor_slabs` (room boundaries are required for slab generation)
- **dependency-fp05-r07**: Validated that `floor_slabs` must be explicitly generated before submission (missing slabs caused prior publication failures)
- **dependency-fp05-r18**: Confirmed `assembled_plan` is sufficient input for `trace_rooms` when fragments are already calibrated
- **dependency-fp05-r12**: Emphasized sequential dependency: wall network preparation (assumed complete) → room tracing → slab generation

## Execution Checklist
1. [Inspect] Confirm `assembled_plan` is in inventory (present in starting_stock)
2. [Inspect] Check if `room_boundaries` exists in available_outputs
   - If missing: Execute `trace_rooms` to generate room boundaries
3. Execute `build_floor_slabs` to produce required output
4. [Inspect] Verify `floor_slabs` is present in confirmed inventory
5. Execute `publish` only when all required outputs are complete

## Cautions
- Cannot rerun completed operations (single-use processing)
- Must avoid executing `calibrate_east_sheet`/`calibrate_west_sheet` (already present in starting_stock)
- Publication will fail if `floor_slabs` is not explicitly generated
- Inventory checks via `inspect` are required before reusing prior steps

Current observations and environment feedback always override this skill.