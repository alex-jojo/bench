# Generate Room Floor Slabs  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Deliver `floor_slabs` for all enclosed rooms by tracing room boundaries from the `assembled_plan` and executing slab generation.  

## Possible Strategies  
1. **Trace room boundaries** using `trace_rooms` to define enclosed spaces.  
2. **Generate floor slabs** via `build_floor_slabs` after confirming room boundaries.  
3. **Verify inventory** for `floor_slabs` before submission.  

## Retrieved Lessons  
- **assemble-complete-floor-plan-model**: Confirms that wall geometry processing (e.g., `trace_rooms`) must precede floor slab generation.  
- **dependency-fp08-r15**: Highlights that `build_floor_slabs` requires `room_boundaries` as a prerequisite.  
- **dependency-fp08-r08**: Validates that `build_floor_slabs` is the sole tool for producing `floor_slabs`.  

## Execution Checklist  
1. **Inspect inventory** to confirm `assembled_plan` and check for existing `room_boundaries`.  
   - If missing, execute `trace_rooms` to generate `room_boundaries`.  
2. **Execute `build_floor_slabs`** to produce `floor_slabs` for all enclosed rooms.  
3. **Verify `floor_slabs`** is in `available_outputs` via `inspect`.  
4. **Use `publish`** only when `floor_slabs` is confirmed and no further processing is required.  

## Cautions  
- **Room boundaries must be traced** before slab generation; skipping this voids the candidate.  
- **Avoid redundant processing** (e.g., re-running `trace_rooms` if `room_boundaries` already exist).  
- **Do not assume `floor_slabs` is generated** without explicitly calling `build_floor_slabs`.  
- **Submission requires `floor_slabs`** in inventory; verify via `inspect` before using `publish`.  

Current observations and environment feedback always override this skill.