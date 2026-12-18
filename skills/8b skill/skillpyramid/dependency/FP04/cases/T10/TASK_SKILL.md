# Door Position Resolution Workflow  
  
This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  
  
## Purpose  
Generate **door_positions** by assembling fragmented drawings, extruding walls, and resolving door coordinates from scheduled openings.  
  
## Possible Strategies  
1. **Assemble source_sheets** into a unified plan using `stitch_sheets`  
2. **Build wall footprints** from source_sheets using `build_wall_footprints`  
3. **Extrude walls** to create solids using `extrude_walls`  
4. **Resolve door positions** from wall solids and assembled plan using `resolve_door_positions`  
5. **Publish** the final door_positions output  
  
## Retrieved Lessons  
- **resolve-door-positions-cut-openings-workflow**: Requires sequential execution of wall extrusion, door resolution, and opening cuts. Adapted to prioritize door_positions output instead of walls_with_openings.  
- **Calibration dependency**: Assembled_plan and metric alignment (via `calibrate_east_sheet`, `calibrate_west_sheet`, and `calibrate_mosaic`) are prerequisites for accurate door positioning.  
  
## Execution Checklist  
1. **Confirm source_sheets** is in available_outputs (starting stock)  
2. **Execute stitch_sheets** to produce assembled_plan  
3. **Run build_wall_footprints** to generate wall_footprints  
4. **Apply extrude_walls** to create wall_solids from wall_footprints  
5. **Use resolve_door_positions** with wall_solids and assembled_plan to generate door_positions  
6. **Verify door_positions** is in available_outputs  
7. **Publish** door_positions using the submission tool  
  
## Cautions  
- Missing any prerequisite (source_sheets, wall_footprints, assembled_plan) voids the candidate  
- Must execute extrude_walls before resolve_door_positions  
- Cannot omit calibration steps (stitch_sheets, calibrate_east_sheet, calibrate_west_sheet) for metric alignment  
- Ensure all intermediate outputs (wall_solids, assembled_plan) are present before final step  
- Limited to 14 calls; optimize for minimal operations  
  
Current observations and environment feedback always override this skill.