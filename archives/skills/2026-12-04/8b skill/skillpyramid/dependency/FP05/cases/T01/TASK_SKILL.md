# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with room floors and walls, including all scheduled door openings, by following a structured workflow that ensures geometric consistency and dependency resolution.

## Possible Strategies
1. **Fragment Calibration**: Calibrate east and west fragments into a unified plan
2. **Wall Network Formation**: Extract axes, split intersections, and weld endpoints
3. **Wall Construction**: Build footprints, extrude walls, resolve door positions, and cut openings
4. **Room and Floor Integration**: Trace rooms and build floor slabs
5. **Final Validation**: Confirm all required outputs before publication

## Retrieved Lessons
- **Mandatory Components**: `floor_slabs` and `wall_solids` are required for `complete_model` (dependency-fp05-r19)
- **Processing Order**: Extrude walls before cutting openings (dependency-fp05-r04)
- **Structured Workflow**: Sequential processing from sheet calibration to final validation (sequential-model-assembly-schema)

## Execution Checklist
1. **Calibrate Fragments**  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to create `east_metric` and `west_metric`  
   - Stitch sheets with `stitch_sheets` to produce `assembled_plan`  
   *Input:* source_sheets  
   *Output:* assembled_plan  

2. **Extract Wall Axes**  
   - Run `extract_wall_axes` to generate `wall_axes`  
   - Split intersections with `split_intersections` to create `split_axes`  
   - Weld endpoints using `weld_endpoints` for `wall_network`  
   *Input:* assembled_plan  
   *Output:* wall_network  

3. **Build Wall Footprints**  
   - Execute `build_wall_footprints` to produce `wall_footprints`  
   - Extrude walls with `extrude_walls` to generate `wall_solids`  
   *Input:* wall_network  
   *Output:* wall_solids  

4. **Resolve Door Positions**  
   - Use `resolve_door_positions` to create `door_positions`  
   - Cut openings with `cut_openings` to produce `walls_with_openings`  
   *Input:* wall_solids, door_positions  
   *Output:* walls_with_openings  

5. **Trace Rooms and Build Floors**  
   - Trace rooms using `trace_rooms` to get `room_boundaries`  
   - Build floor slabs with `build_floor_slabs`  
   *Input:* wall_network, room_boundaries  
   *Output:* floor_slabs  

6. **Final Validation and Submission**  
   - Inspect inventory with `inspect` to confirm `floor_slabs`, `walls_with_openings`, and `room_boundaries`  
   - Publish the complete model using `publish`  
   *Input:* All required outputs  
   *Output:* complete_model  

## Cautions
- **Calibration Dependency**: Ensure east/west fragments are calibrated before assembling  
- **Order Sensitivity**: Extrude walls before cutting openings; skip steps may cause publication rejection  
- **Resource Management**: Monitor work units (12 available) and remaining calls (14) to avoid exhaustion  
- **Verification**: Always inspect inventory before submission to confirm all required outputs are present  

Current observations and environment feedback always override this skill.