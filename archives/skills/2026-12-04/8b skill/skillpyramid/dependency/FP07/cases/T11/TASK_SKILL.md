# Build Floor Slabs from Assembled Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using an assembled plan and wall network preparation sequence.

## Possible Strategies
1. Confirm `assembled_plan` is available from starting stock
2. Trace room boundaries using `trace_rooms` to identify enclosed spaces
3. Extract wall axes and split intersections to prepare wall geometry
4. Weld endpoints to form a coherent wall network
5. Construct floor slabs using the finalized wall network

## Retrieved Lessons
- **Mandatory Wall Network Preparation**: Requires full sequence of axis extraction, splitting, and endpoint welding (from dependency-fp07-r08)
- **Room Boundaries Dependency**: Must execute `trace_rooms` before `build_floor_slabs` (from dependency-fp07-r13)
- **Shared Preparation Sequence**: Uses common wall network operations from dependency-fp07-r01
- **Publication Requirements**: `floor_slabs` must be present for successful `publish` (from dependency-fp07-r02)

## Execution Checklist
1. **Confirm Inputs**: 
   - Check `assembled_plan` exists in available_outputs
   - Verify `source_sheets` are available for any additional processing

2. **Trace Rooms**: 
   - Execute `trace_rooms` to generate `room_boundaries`
   - Confirm `room_boundaries` appears in available_outputs

3. **Extract Wall Axes**: 
   - Run `extract_wall_axes` on `assembled_plan`
   - Verify `wall_axes` is in inventory

4. **Split Intersections**: 
   - Apply `split_intersections` to `wall_axes`
   - Check for `split_axes` output

5. **Weld Endpoints**: 
   - Execute `weld_endpoints` to create `wall_network`
   - Confirm `wall_network` appears in available_outputs

6. **Build Floor Slabs**: 
   - Run `build_floor_slabs` using `wall_network` and `room_boundaries`
   - Verify `floor_slabs` is generated

7. **Final Submission**: 
   - Use `publish` only when `floor_slabs` is confirmed in inventory
   - Ensure remaining_calls > 0 and work_units sufficient for submission

## Cautions
- Missing any intermediate output (room_boundaries, wall_network) will void floor slabs
- Cannot reuse `build_floor_slabs` without proper wall network preparation
- Starting stock includes `assembled_plan` but may require additional processing
- Work units (12 available) must suffice for all operations
- Submission fails if `floor_slabs` is missing from inventory

Current observations and environment feedback always override this skill.