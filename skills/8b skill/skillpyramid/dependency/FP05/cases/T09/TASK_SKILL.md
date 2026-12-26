# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with resolved walls, door openings, and floor slabs using calibrated fragments and sequential construction.

## Possible Strategies
1. Calibrate missing fragments to create a unified plan
2. Construct wall network from footprints and axes
3. Resolve door positions using network geometry
4. Cut openings in wall solids
5. Build floor slabs aligned with room boundaries
6. Validate all required outputs before submission

## Retrieved Lessons
- **Wall Network Dependency**: Requires `wall_network` before door positioning (dependency-fp05-r11)
- **Sequential Wall Preparation**: Must follow build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings (dependency-fp05-r06)
- **Floor Slab Integration**: Needs room boundaries and wall network for alignment (dependency-fp05-r18)

## Execution Checklist
1. **Calibrate West Fragment**  
   - Input: `source_sheets` (implicit)  
   - Tool: `calibrate_west_sheet`  
   - Output: `west_metric`  
   - Verify: Confirm `west_metric` is available  

2. **Stitch Sheets**  
   - Input: `east_metric`, `west_metric`  
   - Tool: `stitch_sheets`  
   - Output: `assembled_plan`  
   - Verify: Confirm `assembled_plan` is available  

3. **Build Wall Footprints**  
   - Input: `assembled_plan`  
   - Tool: `build_wall_footprints`  
   - Output: `wall_footprints`  
   - Verify: Confirm `wall_footprints` is available  

4. **Extrude Walls**  
   - Input: `wall_footprints`  
   - Tool: `extrude_walls`  
   - Output: `wall_solids`  
   - Verify: Confirm `wall_solids` is available  

5. **Extract Wall Axes**  
   - Input: `assembled_plan`  
   - Tool: `extract_wall_axes`  
   - Output: `wall_axes`  
   - Verify: Confirm `wall_axes` is available  

6. **Split Intersections**  
   - Input: `wall_axes`  
   - Tool: `split_intersections`  
   - Output: `split_axes`  
   - Verify: Confirm `split_axes` is available  

7. **Weld Endpoints**  
   - Input: `split_axes`  
   - Tool: `weld_endpoints`  
   - Output: `wall_network`  
   - Verify: Confirm `wall_network` is available  

8. **Resolve Door Positions**  
   - Input: `wall_network`  
   - Tool: `resolve_door_positions`  
   - Output: `door_positions`  
   - Verify: Confirm `door_positions` is available  

9. **Cut Openings**  
   - Input: `wall_solids`, `door_positions`  
   - Tool: `cut_openings`  
   - Output: `walls_with_openings`  
   - Verify: Confirm `walls_with_openings` is available  

10. **Trace Rooms**  
    - Input: `assembled_plan`  
    - Tool: `trace_rooms`  
    - Output: `room_boundaries`  
    - Verify: Confirm `room_boundaries` is available  

11. **Build Floor Slabs**  
    - Input: `room_boundaries`  
    - Tool: `build_floor_slabs`  
    - Output: `floor_slabs`  
    - Verify: Confirm `floor_slabs` is available  

12. **Publish Model**  
    - Input: `floor_slabs`, `walls_with_openings`  
    - Tool: `publish`  
    - Output: `complete_model`  
    - Verify: Confirm all required outputs are present  

## Cautions
- Missing `wall_network` will invalidate door positions and openings
- Resource limits (12 work units) require optimized sequencing
- Cannot repeat completed steps (e.g., `stitch_sheets` or `weld_endpoints`)
- Final submission requires both `floor_slabs` and `walls_with_openings`

Current observations and environment feedback always override this skill.