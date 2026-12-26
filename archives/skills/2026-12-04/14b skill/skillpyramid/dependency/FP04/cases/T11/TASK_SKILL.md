# Room Floor Slab Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construction-delivery of floor slabs (`floor_slabs`) for enclosed rooms using an assembled plan (`assembled_plan`).

## Possible Strategies
1. Confirm `assembled_plan` is available (provided in starting_stock).
2. Use `trace_rooms` to identify room boundaries (`room_boundaries`).
3. Execute `build_floor_slabs` using `room_boundaries` as input.
4. Verify `floor_slabs` is in confirmed inventory.
5. Submit via `publish` tool when all requirements are met.

## Retrieved Lessons
- **dependency-fp04-r15**: Confirms `build_floor_slabs` must be executed after `trace_rooms` produces `room_boundaries`. Failure to do so results in missing `floor_slabs` and rejected publication.
- **building-complete-model-workflow**: Validates sequential phase order: calibration → wall network → room tracing → slab generation.
- **complete-model-assembly-workflow**: Emphasizes `room_boundaries` as prerequisite for `build_floor_slabs`, with explicit verification of required outputs before submission.

## Execution Checklist
1. **Inspect** available_outputs to confirm `assembled_plan` is present (provided in starting_stock).
2. **Check** if `room_boundaries` exists in available_outputs:
   - If absent, execute `trace_rooms` to generate room boundaries.
3. **Execute** `build_floor_slabs` using `room_boundaries` as input.
4. **Inspect** inventory again to confirm `floor_slabs` is present.
5. **Verify** all required outputs (`floor_slabs`) are in confirmed inventory.
6. **Use** `publish` tool to submit the deliverable.

## Cautions
- Do not repeat processing steps already in starting_stock (e.g., `assembled_plan` is pre-supplied).
- Ensure `room_boundaries` are correctly generated before slab construction.
- Verify `floor_slabs` is explicitly present in inventory before using `publish`.
- Avoid using `cut_openings` or `extrude_walls` unless required for dependent tasks (not needed here).

Current observations and environment feedback always override this skill.