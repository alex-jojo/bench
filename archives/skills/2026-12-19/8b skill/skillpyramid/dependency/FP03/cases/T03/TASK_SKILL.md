# Deliver Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using existing wall network data and room boundary detection.

## Possible Strategies
1. Confirm room boundaries exist via `trace_rooms` (required for floor slab construction)
2. Execute `build_floor_slabs` using room boundaries
3. Verify completion before submission

## Retrieved Lessons
- **Room Boundaries Requirement**: `build_floor_slabs` depends on `room_boundaries` (dependency-fp03-r12)
- **Sequential Dependency**: `trace_rooms` must precede `build_floor_slabs` (dependency-fp03-r01)
- **Inventory Validation**: Ensure `floor_slabs` is present before using `publish` (dependency-fp03-r19)

## Execution Checklist
1. **Check Inventory**:  
   - If `room_boundaries` is missing:  
     - Execute `trace_rooms` to generate room boundaries  
2. **Build Floor Slabs**:  
   - Use `build_floor_slabs` with `room_boundaries` as input  
3. **Final Verification**:  
   - Confirm `floor_slabs` is in inventory  
   - Use `publish` to submit deliverable  

## Cautions
- Do not skip `trace_rooms` if `room_boundaries` is absent from starting stock  
- Ensure `build_floor_slabs` is only executed once with valid input  
- Verify all required outputs are present before using `publish`  

Current observations and environment feedback always override this skill.