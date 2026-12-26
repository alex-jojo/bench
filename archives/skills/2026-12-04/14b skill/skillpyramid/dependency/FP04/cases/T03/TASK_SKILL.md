# Room Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs (`floor_slabs`) for enclosed rooms using existing wall network data and room boundary definitions.

## Possible Strategies
1. Confirm room boundaries are defined through tracing operations
2. Execute floor slab construction using room boundaries
3. Verify output completeness before submission

## Retrieved Lessons
- **building-complete-model-workflow**: Sequential phase approach including room tracing and slab construction
- **dependency-fp04-r03**: Room floor slab generation workflow requires wall network processing before room boundary identification
- **dependency-fp04-r15**: Floor slab construction requires explicit execution of `build_floor_slabs` after `trace_rooms` produces `room_boundaries`

## Execution Checklist
1. **Verify prerequisites**:
   - Confirm `wall_network` exists in starting_stock (already present)
   - Ensure `trace_rooms` has not been executed previously (check inventory)

2. **Generate room boundaries**:
   - Execute `trace_rooms` to produce `room_boundaries` if not already present

3. **Construct floor slabs**:
   - Execute `build_floor_slabs` using `room_boundaries` as input

4. **Final verification**:
   - Confirm `floor_slabs` is in confirmed inventory
   - Ensure no redundant processing operations were executed

5. **Submission**:
   - Use `publish` only when `floor_slabs` is confirmed in inventory

## Cautions
- Ensure `room_boundaries` are available before executing `build_floor_slabs`
- Avoid re-running completed operations (e.g., `trace_rooms` if already in inventory)
- Verify metric calibration completeness through `metric_mosaic` in starting_stock before final submission

Current observations and environment feedback always override this skill.