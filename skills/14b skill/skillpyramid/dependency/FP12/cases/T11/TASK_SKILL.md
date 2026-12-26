# Room Floor Slab Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for enclosed rooms in a model-assembly task when starting_stock includes assembled_plan and source_sheets.

## Possible Strategies
1. Use `trace_rooms` to derive room boundaries after ensuring wall_network is available.
2. Execute `build_floor_slabs` using room boundaries as input.
3. Confirm `floor_slabs` is in inventory before publishing.

## Retrieved Lessons
- **complete-model-assembly-workflow**: Emphasizes synchronized floor slabs and wall dependencies. Requires `assembled_plan` and `room_boundaries` for publication.
- **dependency-fp12-r03**: Confirms `trace_rooms` must follow wall-axis processing (`extract_wall_axes`, `split_intersections`, `weld_endpoints`) to derive room boundaries.
- **dependency-fp12-r15**: Highlights that `weld_endpoints` must generate `wall_network` before `trace_rooms` can identify room boundaries.

## Execution Checklist
1. **Inventory Check**: Use `inspect` to confirm `assembled_plan` and `source_sheets` are present in starting_stock.
2. **Wall Network Setup**:
   - If `wall_network` is missing, execute:
     - `extract_wall_axes` → `split_intersections` → `weld_endpoints` (in sequence) to generate `wall_network`.
3. **Room Boundaries**:
   - Run `trace_rooms` using `wall_network` to produce `room_boundaries`.
4. **Floor Slab Generation**:
   - Execute `build_floor_slabs` with `room_boundaries` as input.
5. **Final Verification**:
   - Confirm `floor_slabs` is in confirmed inventory.
   - Use `publish` only when `floor_slabs` matches required_output.

## Cautions
- Avoid repeating processing steps that produce already-listed outputs (e.g., if `wall_network` exists in starting_stock, skip `extract_wall_axes`/`split_intersections`/`weld_endpoints`).
- Ensure `work_units` are sufficient for `build_floor_slabs` (requires 1 work unit).
- Do not call `publish` before verifying `floor_slabs` is confirmed in inventory.

Current observations and environment feedback always override this skill.