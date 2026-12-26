# Floor-Wall-Door Model Construction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model with room floors, walls, and scheduled door openings using calibrated drawings and spatial relationships.

## Possible Strategies
1. Calibrate and assemble source sheets to create a unified plan
2. Construct wall footprints and extrude walls to create solids
3. Resolve door positions and cut openings in wall solids
4. Build floor slabs and integrate all elements into a complete model

## Retrieved Lessons
- **Wall Network Calibration**: Use `split_intersections` and `weld_endpoints` to create a coherent wall network before extruding walls (from dependency-fp09-r04)
- **Sequential Processing**: Follow the order: floor slabs → wall footprints → wall extrusion → door resolution → opening cuts (from dependency-fp09-r18)
- **Publication Dependency**: Ensure all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `assembled_plan`) are present before using `publish` (from dependency-fp09-r09)

## Execution Checklist
1. **Inspect Initial Stock**: Confirm `east_metric` and `source_sheets` are available
2. **Assemble Plan**: 
   - Use `stitch_sheets` to register fragments in a common frame
   - Verify `assembled_plan` is created
3. **Calibrate Wall Network**: 
   - Execute `split_intersections` on wall axes
   - Run `weld_endpoints` to join coincident endpoints
   - Confirm `wall_network` is produced
4. **Build Wall Footprints**: 
   - Use `build_wall_footprints` to create base wall outlines
5. **Extrude Walls**: 
   - Run `extrude_walls` to generate full-height wall solids (`wall_solids`)
6. **Resolve Door Positions**: 
   - Call `resolve_door_positions` to locate openings in model coordinates
   - Verify `door_positions` is produced
7. **Cut Openings**: 
   - Apply `cut_openings` to create openings in wall solids
   - Confirm `walls_with_openings` is generated
8. **Build Floor Slabs**: 
   - Execute `build_floor_slabs` to create room floor surfaces
9. **Finalize Model**: 
   - Use `publish` to export the complete model once all dependencies are satisfied

## Cautions
- **Calibration Dependency**: Requires `east_metric` and `source_sheets` in starting stock
- **Order Sensitivity**: Skipping `extrude_walls` or `resolve_door_positions` will prevent successful publication
- **Resource Management**: Monitor work units (12 available) and remaining calls (14)
- **No Redundant Processing**: Avoid repeating completed operations like `stitch_sheets` or `calibrate_east_sheet`
- **Verification**: Always inspect inventory before critical steps like `publish` to ensure all required outputs are present

Current observations and environment feedback always override this skill.