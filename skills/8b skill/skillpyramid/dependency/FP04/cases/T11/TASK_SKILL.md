# Generate Floor Slabs from Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using an assembled architectural plan and ensure they meet delivery requirements.

## Possible Strategies
1. Use the assembled plan to trace room boundaries
2. Build floor slabs from the traced room boundaries
3. Verify floor slabs are complete before final publication

## Retrieved Lessons
- **Room Boundary Dependency**: Floor slabs require room boundaries (from `trace_rooms`) as input (dependency-fp04-r03)
- **Sequential Execution**: Must trace rooms before building slabs (dependency-fp04-r15)
- **Publication Prerequisite**: Floor slabs are mandatory for successful publication (dependency-fp04-r04)
- **Tool Specificity**: Floor slabs can only be created via `build_floor_slabs` tool (dependency-fp04-r07)

## Execution Checklist
1. **Trace Rooms**: Use `trace_rooms` to identify enclosed spaces from `assembled_plan`  
   - Input: `assembled_plan` (from starting stock)  
   - Output: `room_boundaries`  

2. **Build Floor Slabs**: Execute `build_floor_slabs` with `room_boundaries`  
   - Input: `room_boundaries` (from step 1)  
   - Output: `floor_slabs` (required deliverable)  

3. **Inspect Inventory**: Use `inspect` to confirm `floor_slabs` is in available_outputs  
   - Verify: `floor_slabs` exists in inventory  
   - Check: No missing dependencies for publication  

4. **Final Publication**: Use `publish` when all requirements are met  
   - Requires: `floor_slabs` in inventory  
   - Confirms: Successful delivery of required output  

## Cautions
- Incomplete room tracing may result in missing floor slabs  
- Missing `room_boundaries` will prevent `build_floor_slabs` from executing  
- Ensure `floor_slabs` is present before attempting publication  
- Avoid repeating completed operations (e.g., re-tracing rooms)

Current observations and environment feedback always override this skill.