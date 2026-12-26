# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with floors and walls featuring scheduled door openings by sequentially processing calibrated drawings, resolving door positions, and constructing structural elements.

## Possible Strategies
1. Calibrate both fragments to create a unified coordinate system
2. Assemble the plan from calibrated fragments
3. Create wall networks from axis data
4. Construct wall solids and resolve door positions
5. Build floor slabs based on room boundaries
6. Validate all required outputs before finalizing

## Retrieved Lessons
- **Calibration dependency**: Both east and west fragments must be calibrated for accurate coordinate alignment (from dependency-fp01-r07)
- **Sequential processing**: Wall construction must precede door openings (from dependency-fp01-r04)
- **Publication requirement**: Floor slabs are mandatory for final deliverable (from dependency-fp01-r03)
- **Network creation**: Wall axes must be split and endpoints welded for continuous networks (from dependency-fp01-r14)

## Execution Checklist
1. **Calibrate West Fragment**  
   - Action: `calibrate_west_sheet`  
   - Input: `source_sheets`  
   - Output: `west_metric`  
   - Check: Confirm `west_metric` appears in available_outputs

2. **Assemble Plan**  
   - Action: `stitch_sheets`  
   - Input: `east_metric`, `west_metric`  
   - Output: `assembled_plan`  
   - Check: Verify `assembled_plan` is in inventory

3. **Extract Wall Axes**  
   - Action: `extract_wall_axes`  
   - Input: `assembled_plan`  
   - Output: `wall_axes`  
   - Check: Ensure `wall_axes` is available

4. **Split Intersections**  
   - Action: `split_intersections`  
   - Input: `wall_axes`  
   - Output: `split_axes`  
   - Check: Confirm `split_axes` is present

5. **Weld Endpoints**  
   - Action: `weld_endpoints`  
   - Input: `split_axes`  
   - Output: `wall_network`  
   - Check: Validate `wall_network` exists

6. **Build Wall Footprints**  
   - Action: `build_wall_footprints`  
   - Input: `wall_network`  
   - Output: `wall_footprints`  
   - Check: Ensure `wall_footprints` is available

7. **Extrude Walls**  
   - Action: `extrude_walls`  
   - Input: `wall_footprints`  
   - Output: `wall_solids`  
   - Check: Confirm `wall_solids` is in inventory

8. **Resolve Door Positions**  
   - Action: `resolve_door_positions`  
   - Input: `wall_network`  
   - Output: `door_positions`  
   - Check: Verify `door_positions` exists

9. **Cut Openings**  
   - Action: `cut_openings`  
   - Input: `wall_solids`, `door_positions`  
   - Output: `walls_with_openings`  
   - Check: Confirm `walls_with_openings` is available

10. **Trace Rooms**  
    - Action: `trace_rooms`  
    - Input: `wall_network`  
    - Output: `room_boundaries`  
    - Check: Ensure `room_boundaries` is present

11. **Build Floor Slabs**  
    - Action: `build_floor_slabs`  
    - Input: `room_boundaries`  
    - Output: `floor_slabs`  
    - Check: Verify `floor_slabs` is in inventory

12. **Final Inspection**  
    - Action: `inspect`  
    - Input: None  
    - Output: Resource status and available_outputs  
    - Check: Confirm `floor_slabs`, `walls_with_openings`, and `room_boundaries` are present

13. **Publish Model**  
    - Action: `publish`  
    - Input: None  
    - Output: `complete_model`  
    - Check: Ensure all required outputs are in inventory and work units remain sufficient

## Cautions
- Starting stock only includes east_metric; west fragment must be calibrated separately
- Work units are limited (12 available); prioritize critical steps first
- Publication is invalid without all required outputs (floor_slabs, walls_with_openings, room_boundaries)
- Avoid repeating completed operations to prevent voiding the candidate

Current observations and environment feedback always override this skill.