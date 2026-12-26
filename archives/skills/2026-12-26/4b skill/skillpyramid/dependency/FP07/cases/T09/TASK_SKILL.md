# Build Complete Room Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinate architectural modeling workflows to generate floor slabs, walls with door openings, and an assembled plan by calibrating fragments, tracing rooms, and resolving wall intersections.

## Possible Strategies
1. Calibrate east/west fragments to align the drawing.  
2. Trace room boundaries and weld wall endpoints to create a coherent network.  
3. Resolve door positions using split axes and wall network.  
4. Extrude walls, cut openings, and build slabs with room boundaries.  
5. Stitch fragments into a unified plan for submission.  

## Retrieved Lessons
- **Calibrate fragments first**: Use `calibrate_west_sheet` to generate `west_metric` (east is already calibrated).  
- **Trace rooms and weld walls**: `trace_rooms` and `weld_endpoints` ensure coherent wall networks.  
- **Resolve door positions**: `resolve_door_positions` aligns openings with room boundaries.  
- **Stitch sheets**: `stitch_sheets` combines east/west metrics into `assembled_plan`.  

## Execution Checklist
1. **Calibrate West Fragment**:  
   - Check if `west_metric` is available. If not, call `calibrate_west_sheet`.  
2. **Stitch Sheets**:  
   - Use `stitch_sheets` to generate `assembled_plan` from `east_metric` and `west_metric`.  
3. **Trace Rooms**:  
   - Call `trace_rooms` to extract `room_boundaries` from the wall network.  
4. **Weld Endpoints**:  
   - Use `weld_endpoints` to join wall axes into a network (`wall_network`).  
5. **Resolve Door Positions**:  
   - Call `resolve_door_positions` with `split_axes` and `wall_network` to get `door_positions`.  
6. **Extrude Walls**:  
   - Use `extrude_walls` to generate `wall_solids` from `wall_axes`.  
7. **Cut Openings**:  
   - Call `cut_openings` with `door_positions` and `wall_solids` to create `walls_with_openings`.  
8. **Build Floor Slabs**:  
   - Use `build_floor_slabs` with `room_boundaries` and `wall_network` to generate `floor_slabs`.  
9. **Publish**:  
   - Confirm `floor_slabs`, `walls_with_openings`, and `assembled_plan` are in inventory.  

## Cautions
- **No redundant processing**: Do not reprocess `floor_slabs` or `walls_with_openings` once produced.  
- **Calibrate fragments first**: Ensure `east_metric` and `west_metric` are aligned before stitching.  
- **Verify door alignment**: `door_positions` must match `room_boundaries` to avoid mismatches.  
- **Use only required tools**: Skip steps if inputs are missing (e.g., `split_axes` may be optional if `wall_network` is sufficient).  

Current observations and environment feedback always override this skill.