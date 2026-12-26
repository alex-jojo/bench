# Room Floor Slab Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `floor_slabs` for enclosed rooms by leveraging the `assembled_plan` and ensuring room boundaries are available for slab construction.

## Possible Strategies
1. Confirm `assembled_plan` contains room boundary data or derive it via `trace_rooms` after preparing wall network
2. Execute `build_floor_slabs` with room boundaries as input
3. Submit via `publish` when `floor_slabs` are confirmed

## Retrieved Lessons
- dependency-fp10-r06: Highlights room floor delivery workflow with reused wall network preparation
- dependency-fp10-r14: Emphasizes sequential processing for wall network and room boundary preparation
- dependency-fp10-r15: Confirms `trace_rooms` must precede `build_floor_slabs` to define room boundaries

## Execution Checklist
1. **Confirm assembled_plan availability**: Verify `assembled_plan` is present in starting_stock
2. **Prepare wall network** (if not already available):
   - Run `extract_wall_axes` on `assembled_plan` to generate `wall_axes`
   - Execute `split_intersections` on `wall_axes` to create `split_axes`
   - Use `weld_endpoints` on `split_axes` to produce `wall_network`
3. **Derive room boundaries**:
   - Use `trace_rooms` with `wall_network` to generate `room_boundaries`
4. **Build floor slabs**:
   - Execute `build_floor_slabs` using `room_boundaries` as input
5. **Verify completion**:
   - Confirm `floor_slabs` are present in confirmed inventory
6. **Submit deliverable**:
   - Use `publish` only when `floor_slabs` are confirmed

## Cautions
- Avoid redundant processing of wall network steps (extract/split/weld) if already completed
- Ensure `wall_network` is fully prepared before executing `trace_rooms`
- Do not repeat `build_floor_slabs` - single-use operations void the candidate
- Verify `assembled_plan` is properly calibrated before tracing rooms
- Respect single-use processing constraints: repeating any step ends the order

Current observations and environment feedback always override this skill.