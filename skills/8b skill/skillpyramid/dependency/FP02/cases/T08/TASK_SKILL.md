# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using room boundaries as input, ensuring compliance with the required output and workflow dependencies.

## Possible Strategies
1. **Trace Room Boundaries**: Use `trace_rooms` to identify enclosed rooms from wall networks.
2. **Build Floor Slabs**: Execute `build_floor_slabs` with room boundaries as input to generate the required output.
3. **Verify Completion**: Confirm `floor_slabs` is in the inventory before submission.

## Retrieved Lessons
- **dependency-fp02-r02**: `build_floor_slabs` must follow `trace_rooms` to ensure room boundaries are defined.
- **dependency-fp02-r15**: `floor_slabs` must be built before `publish` to avoid publication rejection.
- **sequential-floor-plan-assembly**: Floor slabs are a critical final step in the floor-plan workflow.

## Execution Checklist
1. **Check Room Boundaries**: Ensure `room_boundaries` exists in `available_outputs` (from `trace_rooms`).  
   - If missing, prioritize `trace_rooms` before proceeding.  
2. **Build Floor Slabs**: Execute `build_floor_slabs` with `room_boundaries` as input.  
   - Consumes 1 work unit.  
3. **Verify Inventory**: Use `inspect` to confirm `floor_slabs` is in `available_outputs`.  
4. **Submit Deliverable**: Call `publish` only when `floor_slabs` is confirmed.  

## Cautions
- **Prerequisite Dependency**: Skipping `trace_rooms` will block `build_floor_slabs`.  
- **Single Use**: `build_floor_slabs` cannot be reused if `room_boundaries` are missing.  
- **Submission Guardrail**: Publish only when `floor_slabs` is explicitly present in inventory.  

Current observations and environment feedback always override this skill.