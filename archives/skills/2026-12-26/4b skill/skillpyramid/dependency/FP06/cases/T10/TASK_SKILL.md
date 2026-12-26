# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates by calibrating fragments, stitching sheets, and processing wall data.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align east and west drawing fragments.  
2. **Stitch Sheets**: Apply `stitch_sheets` to register fragments into a common frame.  
3. **Extract Wall Axes**: Use `extract_wall_axes` to identify wall axes across the plan.  
4. **Extrude Walls**: Generate full-height wall solids via `extrude_walls`.  
5. **Resolve Door Positions**: Execute `resolve_door_positions` to locate openings in model coordinates.  

## Retrieved Lessons
- **Sequential Processing**: Follow the `floor-plan-model-construction-sequence` to ensure wall network and axis preparation.  
- **Model Coordinates**: `resolve_door_positions` requires wall axes (`wall_axes`) and wall network (`wall_network`) as inputs.  
- **Target Alignment**: Ensure `stitch_sheets` and `calibrate_mosaic` are used to validate fragment alignment before resolving doors.  

## Execution Checklist
1. **Calibrate East/West Sheets**:  
   - Command: `calibrate_east_sheet`  
   - Command: `calibrate_west_sheet`  
   - Output: `east_metric`, `west_metric`  

2. **Stitch Fragments**:  
   - Command: `stitch_sheets`  
   - Output: `assembled_plan`  

3. **Extract Wall Axes**:  
   - Command: `extract_wall_axes`  
   - Output: `wall_axes`  

4. **Extrude Walls**:  
   - Command: `extrude_walls`  
   - Output: `wall_solids`  

5. **Resolve Door Positions**:  
   - Command: `resolve_door_positions`  
   - Output: `door_positions`  

6. **Publish**:  
   - Command: `publish`  
   - Condition: All artifacts (`door_positions`, `assembled_plan`, `metric_mosaic`) must be confirmed in `available_outputs`.  

## Cautions
- **Prerequisite Checks**: Ensure `wall_axes` and `wall_network` are available before calling `resolve_door_positions`.  
- **Avoid Redundancy**: Do not re-run completed operations (e.g., `calibrate_east_sheet` after `east_metric` is confirmed).  
- **Resource Management**: Monitor work units and calls to avoid exceeding limits.  
- **Final Validation**: `publish` is irreversible; confirm all required outputs are in `available_outputs` before executing.  

Current observations and environment feedback always override this skill.