# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete floor-plan model with calibrated drawings, extruded walls, and resolved door openings to meet the target deliverable (`complete_model`).

## Possible Strategies
1. **Calibrate and Assemble Sheets**: Calibrate east and west fragments, then stitch to create an assembled plan.  
2. **Generate Structural Elements**: Build wall footprints, extrude walls into solids, and trace room boundaries.  
3. **Resolve Door Openings**: Use spatial relationships to locate door positions and cut openings in wall solids.  
4. **Finalize Model**: Construct floor slabs and validate all required outputs before publication.  

## Retrieved Lessons
- **Door Positioning Dependencies**: `resolve_door_positions` requires `assembled_plan`, `wall_network`, and `room_boundaries` (from `dependency-fp03-r03`).  
- **Sequential Wall Processing**: `build_wall_footprints → extrude_walls → cut_openings` is mandatory for `walls_with_openings` (from `dependency-fp03-r16`).  
- **Critical Output Validation**: `publish` requires `floor_slabs`, `walls_with_openings`, and `room_boundaries` (from `dependency-fp03-r19`).  

## Execution Checklist
1. **Calibrate Sheets**:  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
   - Stitch sheets with `stitch_sheets` to create `assembled_plan`.  

2. **Build Wall Network**:  
   - Extract wall axes with `extract_wall_axes` → split intersections with `split_intersections` → weld endpoints with `weld_endpoints` to form `wall_network`.  

3. **Trace Rooms**:  
   - Use `trace_rooms` to generate `room_boundaries`.  

4. **Extrude Walls**:  
   - Build wall footprints with `build_wall_footprints` → extrude walls with `extrude_walls` to produce `wall_solids`.  

5. **Resolve Door Positions**:  
   - Use `resolve_door_positions` to determine opening locations (requires `assembled_plan`, `wall_network`, and `room_boundaries`).  

6. **Cut Openings**:  
   - Apply openings to wall solids with `cut_openings` to create `walls_with_openings`.  

7. **Build Floor Slabs**:  
   - Use `build_floor_slabs` to generate `floor_slabs`.  

8. **Publish**:  
   - Verify inventory contains `floor_slabs`, `walls_with_openings`, and `room_boundaries` → use `publish` to finalize `complete_model`.  

## Cautions
- **Missing Prerequisites**: Skipping steps like `extrude_walls` or `trace_rooms` will void the workflow.  
- **Calibration Necessity**: Calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) is required unless inputs are pre-calibrated.  
- **Door Position Accuracy**: Incorrect spatial relationships during `resolve_door_positions` will fail `cut_openings`.  
- **Resource Limits**: Monitor work units (`work_units`: 12) and remaining calls (`remaining_calls`: 14) to avoid exceeding limits.  

Current observations and environment feedback always override this skill.