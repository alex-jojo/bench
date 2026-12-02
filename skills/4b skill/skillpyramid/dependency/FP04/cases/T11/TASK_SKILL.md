# Deliver Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the assembled plan and required tools.

## Possible Strategies
1. Confirm the availability of `assembled_plan` from starting stock.
2. Use `trace_rooms` to identify room boundaries.
3. Execute `build_floor_slabs` to create the required output.
4. Publish the final result when all artifacts are confirmed.

## Retrieved Lessons
- **comprehensive-floor-plan-modeling**: Requires sequential processing of wall/room relationships (trace_rooms → build_floor_slabs).
- **dependency-fp04-r03**: Enclosed rooms need `trace_rooms` and `wall_network` for accurate floor slab generation.
- **dependency-fp04-r07**: `build_floor_slabs` is the only tool explicitly producing `floor_slabs`, so it must be called.

## Execution Checklist
1. **Confirm `assembled_plan` is available** in the inventory (from starting_stock).
2. **Run `trace_rooms`** to extract room boundaries (`room_boundaries`).
3. **Execute `build_floor_slabs`** using `room_boundaries` as input.
4. **Verify `floor_slabs`** is in the confirmed inventory.
5. **Call `publish`** only when all required outputs (`floor_slabs`) are confirmed.

## Cautions
- Ensure `trace_rooms` is executed before `build_floor_slabs` to establish room boundaries.
- Do not reuse `floor_slabs` if it already exists in the inventory (single-use rule).
- Validate `assembled_plan` is fully validated before proceeding.
- If `room_boundaries` are missing, the final `publish` will fail.