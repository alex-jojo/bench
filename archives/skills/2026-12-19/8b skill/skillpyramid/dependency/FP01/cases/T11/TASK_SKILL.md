# Floor Slab Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using calibrated architectural drawings and publish the deliverable.

## Possible Strategies
1. Use existing `assembled_plan` to identify room boundaries via `trace_rooms`
2. Construct wall footprints from the assembled plan
3. Extrude walls to create full-height solids
4. Resolve door positions for accurate slab cutting
5. Build final floor slabs using room boundaries
6. Publish the completed floor slabs

## Retrieved Lessons
- **Floor Slab Necessity**: `build_floor_slabs` must be executed before publication (dependency-fp01-r03)
- **Sequential Construction**: Requires `weld_endpoints → trace_rooms → build_floor_slabs` sequence (dependency-fp01-r20)
- **Layered Approach**: Follows hierarchical-model-completion-workflow's structured sequence for model completeness

## Execution Checklist
1. **Confirm Room Boundaries**: 
   - Use `trace_rooms` on `assembled_plan` to generate `room_boundaries`
   - Verify `room_boundaries` is in available_outputs

2. **Construct Wall Footprints**: 
   - Execute `build_wall_footprints` from `assembled_plan`
   - Ensure `wall_footprints` is available

3. **Extrude Walls**: 
   - Run `extrude_walls` to create `wall_solids`
   - Confirm `wall_solids` is in inventory

4. **Resolve Door Positions**: 
   - Use `resolve_door_positions` on `wall_solids`
   - Verify `door_positions` is available

5. **Cut Openings**: 
   - Execute `cut_openings` with `door_positions`
   - Ensure `walls_with_openings` is generated

6. **Build Floor Slabs**: 
   - Run `build_floor_slabs` using `room_boundaries`
   - Confirm `floor_slabs` is in available_outputs

7. **Publish Deliverable**: 
   - Use `publish` only when all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed
   - Verify remaining_work_units ≥ 0 before final submission

## Cautions
- **Prerequisite Dependency**: Missing `wall_network` (from `weld_endpoints`) may prevent successful `trace_rooms`
- **Order Sensitivity**: Skipping `trace_rooms` or `build_floor_slabs` will invalidate the workflow
- **Resource Management**: Monitor remaining_work_units (initially 12) to avoid exceeding limits
- **Inventory Validation**: Always inspect available_outputs before proceeding to next steps

Current observations and environment feedback always override this skill.