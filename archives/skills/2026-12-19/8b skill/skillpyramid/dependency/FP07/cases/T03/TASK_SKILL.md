# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using room boundaries and wall network data from the inventory.

## Possible Strategies
1. **Trace Room Boundaries**: Use `trace_rooms` to identify enclosed rooms and their boundaries, as this is a prerequisite for floor slab construction.
2. **Build Floor Slabs**: Execute `build_floor_slabs` after confirming room boundaries exist in the inventory.
3. **Publish Deliverable**: Use the `publish` tool once `floor_slabs` is confirmed in the inventory.

## Retrieved Lessons
- **Room Boundary Dependency**: `trace_rooms` must precede `build_floor_slabs` (from `dependency-fp07-r13`).  
- **Calibration Context**: Pre-calibrated fragments (`east_metric`, `west_metric`) are available, but `assembled_plan` is already in the starting stock, eliminating the need for additional calibration steps.  
- **Publication Precondition**: `floor_slabs` is a required output for successful publication (from `dependency-fp07-r02`).  

## Execution Checklist
1. **Confirm Room Boundaries**:  
   - Use `inspect` to check if `room_boundaries` is in the inventory.  
   - If missing, execute `trace_rooms` to generate it.  
2. **Build Floor Slabs**:  
   - Execute `build_floor_slabs` after `room_boundaries` is confirmed.  
3. **Verify Output**:  
   - Use `inspect` to ensure `floor_slabs` is in the inventory.  
4. **Publish Deliverable**:  
   - Call `publish` only if `floor_slabs` is confirmed and remaining calls > 0.  

## Cautions
- **Missing Room Boundaries**: The starting stock does not include `room_boundaries`, so `trace_rooms` is mandatory.  
- **Single-Use Constraints**: Repeating `trace_rooms` or `build_floor_slabs` after their outputs are confirmed will void the workflow.  
- **Publication Dependency**: Ensure `floor_slabs` is the only required output before calling `publish`; missing artifacts will fail submission.  

Current observations and environment feedback always override this skill.