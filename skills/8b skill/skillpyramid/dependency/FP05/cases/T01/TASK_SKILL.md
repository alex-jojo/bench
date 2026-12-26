# Complete Architectural Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated walls, floors, and door openings by sequentially processing source sheets through calibration, wall/floor construction, door positioning, and opening creation.

## Possible Strategies
1. Calibrate and stitch source sheets into an assembled plan
2. Construct wall footprints and extrude to full-height solids
3. Resolve wall geometry via network construction
4. Locate door positions using resolved wall network
5. Cut openings in walls with resolved door positions
6. Build floor slabs aligned with room boundaries
7. Verify all required outputs for publication

## Retrieved Lessons
- **Wall Network Dependency**: Requires `construct-wall-network` before door positioning (dependency-fp05-r11)
- **Sequential Wall Preparation**: Must follow build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings (dependency-fp05-r06)
- **Calibration Sequence**: Needs east/west sheet calibration before stitching (dependency-fp05-r19)
- **Opening Dependency Chain**: Door positions must precede openings (dependency-fp05-r10)
- **Resource Management**: Limited to 12 work units and 14 calls (task_instruction)

## Execution Checklist
1. **Calibrate Fragments**  
   - Action: `calibrate_east_sheet` and `calibrate_west_sheet`  
   - Inputs: `source_sheets`  
   - Output: `east_metric`, `west_metric`  
   - Check: Confirm both metrics are in inventory

2. **Stitch Sheets**  
   - Action: `stitch_sheets`  
   - Inputs: `east_metric`, `west_metric`  
   - Output: `assembled_plan`  
   - Check: Verify `assembled_plan` exists

3. **Build Wall Footprints**  
   - Action: `build_wall_footprints`  
   - Inputs: `assembled_plan`  
   - Output: `wall_footprints`  
   - Check: Confirm `wall_footprints` is available

4. **Extrude Walls**  
   - Action: `extrude_walls`  
   - Inputs: `wall_footprints`  
   - Output: `wall_solids`  
   - Check: Ensure `wall_solids` is in inventory

5. **Construct Wall Network**  
   - Action: `extract_wall_axes` → `split_intersections` → `weld_endpoints`  
   - Inputs: `assembled_plan`, `wall_solids`  
   - Output: `wall_network`  
   - Check: Verify `wall_network` is complete

6. **Resolve Door Positions**  
   - Action: `resolve_door_positions`  
   - Inputs: `wall_network`  
   - Output: `door_positions`  
   - Check: Confirm `door_positions` exists

7. **Cut Openings**  
   - Action: `cut_openings`  
   - Inputs: `wall_solids`, `door_positions`  
   - Output: `walls_with_openings`  
   - Check: Ensure `walls_with_openings` is available

8. **Build Floor Slabs**  
   - Action: `build_floor_slabs`  
   - Inputs: `room_boundaries` (derived from `trace_rooms`)  
   - Output: `floor_slabs`  
   - Check: Verify `floor_slabs` is in inventory

9. **Publish Model**  
   - Action: `publish`  
   - Inputs: `floor_slabs`, `walls_with_openings`, `assembled_plan`  
   - Check: Confirm all required outputs are present

## Cautions
- **Sequential Dependency**: Missing any prerequisite (e.g., `wall_network`) blocks subsequent steps
- **Resource Limits**: 12 work units available - avoid redundant operations
- **Inventory Checks**: Always verify outputs before proceeding to next step
- **No Repeats**: Completed processing cannot be reused
- **Submission Requirement**: Only use `publish` when all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed

Current observations and environment feedback always override this skill.