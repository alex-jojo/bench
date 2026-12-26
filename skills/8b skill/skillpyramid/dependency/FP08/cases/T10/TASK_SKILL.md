# Deliver Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using source sheets and sequential processing to generate the required output.

## Possible Strategies
1. **Assemble Source Sheets**: Use `stitch_sheets` to create an assembled plan from source sheets.
2. **Extrude Walls**: Generate full-height wall solids from wall footprints.
3. **Cut Openings**: Create openings in walls based on scheduled door positions.
4. **Resolve Positions**: Locate door openings in model coordinates using wall solids and openings.

## Retrieved Lessons
- **Dependency Chain**: `resolve_door_positions` requires `walls_with_openings` from `cut_openings` (dependency-fp08-r11).
- **Sequential Processing**: Wall extrusion (`extrude_walls`) must precede opening cuts (dependency-fp08-r16).
- **Stitching Requirement**: Source sheets must be stitched into an assembled plan before proceeding (dependency-fp08-r02).

## Execution Checklist
1. **Stitch Sheets**: Use `stitch_sheets` to create `assembled_plan` from source sheets.  
   - *Input*: source_sheets  
   - *Output*: assembled_plan  

2. **Extrude Walls**: Run `extrude_walls` to generate `wall_solids` from wall footprints.  
   - *Input*: wall_footprints (derived from source sheets)  
   - *Output*: wall_solids  

3. **Cut Openings**: Execute `cut_openings` to produce `walls_with_openings` using wall solids.  
   - *Input*: wall_solids  
   - *Output*: walls_with_openings  

4. **Resolve Positions**: Apply `resolve_door_positions` to determine door coordinates.  
   - *Input*: walls_with_openings  
   - *Output*: door_positions  

5. **Publish Output**: Use `publish` to finalize the deliverable once `door_positions` is confirmed.  
   - *Input*: door_positions  
   - *Output*: Task completion  

## Cautions
- **Missing Inputs**: If `assembled_plan` or `wall_solids` are absent, prior steps must be executed first.  
- **Tool Dependencies**: `cut_openings` and `resolve_door_positions` are critical and cannot be skipped.  
- **No Parallel Steps**: Process each operation sequentially to avoid invalidating the workflow.  
- **Calibration Optional**: Calibration tools (`calibrate_east_sheet`, etc.) are not required if `assembled_plan` is already in the starting stock.  

Current observations and environment feedback always override this skill.