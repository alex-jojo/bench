# Door Position Resolution from Source Sheets

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door positions in model coordinates from fragmented architectural drawings using sequential processing of source sheets.

## Possible Strategies
1. Assemble fragmented source sheets into a unified plan
2. Calibrate fragments for metric alignment
3. Extract and process wall axes
4. Construct wall network and extrude walls
5. Cut openings based on door schedules
6. Resolve door positions in model coordinates

## Retrieved Lessons
- **Wall Extrusion Dependency**: `extrude_walls` must precede `cut_openings` to create wall solids (dependency-fp07-r09)
- **Axis Processing**: `split_intersections` and `weld_endpoints` are required to form usable wall networks (dependency-fp07-r03)
- **Calibration Independence**: `calibrate_east_sheet`/`calibrate_west_sheet` are not required if `assembled_plan` is already available (dependency-fp07-r03)
- **Direct Resolution**: `resolve_door_positions` is the final step but requires `walls_with_openings` as input (dependency-fp07-r07)

## Execution Checklist
1. **Stitch Sheets**: `stitch_sheets` to create `assembled_plan` from source_sheets
2. **Extract Axes**: `extract_wall_axes` to identify wall lines
3. **Split Axes**: `split_intersections` to handle crossing lines
4. **Weld Endpoints**: `weld_endpoints` to form continuous wall network
5. **Extrude Walls**: `extrude_walls` to create 3D wall solids
6. **Cut Openings**: `cut_openings` to mark door openings in walls
7. **Resolve Positions**: `resolve_door_positions` to calculate model coordinates
8. **Publish Output**: `publish` when `door_positions` is confirmed

## Cautions
- Missing any prerequisite output (e.g., `wall_solids`) will void the process
- Calibration steps are unnecessary if `assembled_plan` is already available
- Sequential execution is critical - reversing steps will fail
- Always verify available_outputs before each action

Current observations and environment feedback always override this skill.