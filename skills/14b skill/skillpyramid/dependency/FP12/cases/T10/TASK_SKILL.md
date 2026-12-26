# Resolve Door Positions in Model Coordinates  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Resolve door positions in model coordinates for a deliverable requiring `door_positions`, with dependencies on calibrated source sheets and assembled wall networks.  

## Possible Strategies  
1. Calibrate source sheets (east/west fragments) to establish metric references.  
2. Stitch fragments into a unified plan.  
3. Process wall axes into a network via splitting and welding.  
4. Trace room boundaries to contextualize openings.  
5. Explicitly invoke `resolve_door_positions` once prerequisites are met.  
6. Confirm `door_positions` in inventory before submission.  

## Retrieved Lessons  
- **dependency-fp12-r07**: Resolving door positions requires a confirmed `wall_network` (via `weld_endpoints`) and `room_boundaries` (via `trace_rooms`).  
- **dependency-fp12-r14**: `resolve_door_positions` must be explicitly called; it does not auto-generate from prior steps.  
- **complete-model-assembly-workflow**: Assembling plans and calibrating fragments ensures spatial consistency for accurate door positioning.  

## Execution Checklist  
1. **Calibrate Source Sheets**:  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
   - Confirm outputs are in inventory.  

2. **Assemble Plan**:  
   - Use `stitch_sheets` to combine fragments into `assembled_plan`.  

3. **Process Wall Axes**:  
   - Use `extract_wall_axes` to produce `wall_axes`.  
   - Use `split_intersections` to generate `split_axes`.  

4. **Construct Wall Network**:  
   - Use `weld_endpoints` to join axes into `wall_network`.  

5. **Trace Rooms**:  
   - Use `trace_rooms` to derive `room_boundaries`.  

6. **Resolve Door Positions**:  
   - Use `resolve_door_positions` (requires `wall_network` and `room_boundaries`).  
   - Confirm `door_positions` is in inventory.  

7. **Publish**:  
   - Use `publish` only when `door_positions` is confirmed.  

## Cautions  
- Avoid redundant processing (e.g., reusing `wall_solids` or `floor_slabs` unless explicitly required).  
- Ensure `calibrate_east_sheet` and `calibrate_west_sheet` complete before stitching.  
- `resolve_door_positions` must be explicitly called; it does not auto-generate.  
- Verify `wall_network` and `room_boundaries` are confirmed before resolving door positions.  

Current observations and environment feedback always override this skill.