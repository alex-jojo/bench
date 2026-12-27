# Construct Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Unify sequential wall and room processing to assemble a complete floor-plan model through structured architectural workflows. The final deliverable is `floor_slabs` for every enclosed room.

## Possible Strategies
1. **Calibrate fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align drawing fragments.  
2. **Stitch fragments**: Use `stitch_sheets` to create an `assembled_plan`.  
3. **Trace rooms**: Use `trace_rooms` to identify room boundaries (`room_boundaries`).  
4. **Resolve door positions**: Use `resolve_door_positions` to locate openings in model coordinates.  
5. **Cut openings**: Use `cut_openings` to integrate door placements into walls (`walls_with_openings`).  
6. **Build floor slabs**: Use `build_floor_slabs` to generate `floor_slabs` for all enclosed rooms.  
7. **Publish**: Use `publish` only when all required artifacts (`floor_slabs`, `walls_with_openings`, etc.) are confirmed.  

## Retrieved Lessons
- **Calibration**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align fragments, as `assembled_plan` may not be pre-existing.  
- **Sequential dependency**: `trace_rooms` must precede `resolve_door_positions`, which must precede `cut_openings`.  
- **Final step**: `build_floor_slabs` is the only tool producing `floor_slabs`; it must be executed after all prerequisites.  

## Execution Checklist
1. **Calibrate east and west sheets**:  
   - Use `calibrate_east_sheet` (produces `east_metric`) and `calibrate_west_sheet` (produces `west_metric`).  
   - Ensure `east_metric` and `west_metric` are confirmed in inventory.  

2. **Stitch sheets**:  
   - Use `stitch_sheets` (produces `assembled_plan`).  
   - Confirm `assembled_plan` is in inventory.  

3. **Trace rooms**:  
   - Use `trace_rooms` (produces `room_boundaries`).  
   - Confirm `room_boundaries` is confirmed.  

4. **Resolve door positions**:  
   - Use `resolve_door_positions` (produces `door_positions`).  
   - Confirm `door_positions` is confirmed.  

5. **Cut openings**:  
   - Use `cut_openings` (produces `walls_with_openings`).  
   - Confirm `walls_with_openings` is confirmed.  

6. **Build floor slabs**:  
   - Use `build_floor_slabs` (produces `floor_slabs`).  
   - Confirm `floor_slabs` is confirmed.  

7. **Publish**:  
   - Use `publish` only when `floor_slabs` and all other required outputs are confirmed.  

## Cautions
- **No repetition**: Do not re-run `calibrate_east_sheet` or `calibrate_west_sheet` if `east_metric` and `west_metric` are already confirmed.  
- **Order dependency**: Skipping `trace_rooms` or `resolve_door_positions` will void the candidate.  
- **Resource limits**: Use `work_units` efficiently; exceeding limits voids the candidate.  
- **Inventory checks**: Always verify required outputs (e.g., `room_boundaries`, `door_positions`) before proceeding.  

Current observations and environment feedback always override this skill.