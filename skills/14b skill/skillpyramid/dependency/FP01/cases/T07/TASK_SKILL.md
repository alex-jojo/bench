# Wall Model with Scheduled Openings Assembly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Floor-plan-assembly: Deliver walls_with_openings by extruding walls, resolving door positions, and cutting openings.  

## Possible Strategies  
1. **Verify wall_solids availability**: Use `build_wall_footprints` and `extrude_walls` if wall_solids are missing.  
2. **Ensure door_positions**: Execute `resolve_door_positions` after wall axes or assembled plan data is available.  
3. **Cut openings**: Use `cut_openings` to finalize walls_with_openings.  
4. **Confirm inventory**: Only use `publish` when walls_with_openings is confirmed.  

## Retrieved Lessons  
- **Extrude Walls Then Cut Openings for Final Output** (dependency-fp01-r04): Confirms `extrude_walls` must precede `cut_openings`.  
- **Floor-Plan Assembly Workflow** (floor-plan-assembly-publication-workflow): Contextualizes that `resolve_door_positions` depends on assembled plan or wall axes.  
- **Resolve Door Positions for Scheduled Openings** (dependency-fp01-r07): Emphasizes that `resolve_door_positions` is mandatory for door_positions.  

## Execution Checklist  
1. **Inspect inventory**: Check if `wall_solids` exist. If not, execute:  
   - `build_wall_footprints` (requires source_sheets).  
   - `extrude_walls` (produces wall_solids).  
2. **Resolve door positions**: Execute `resolve_door_positions` (requires assembled_plan or wall_axes).  
3. **Cut openings**: Use `cut_openings` (requires wall_solids and door_positions).  
4. **Publish**: Confirm `walls_with_openings` is in inventory before calling `publish`.  

## Cautions  
- Avoid repeating completed operations (use `inspect` to check `episode_completed_operations`).  
- Ensure work_units ≥ 3 (extrude_walls + resolve_door_positions + cut_openings).  
- Do not call `publish` before `walls_with_openings` is explicitly generated.  
- If `assembled_plan` is missing, `stitch_sheets` and `calibrate_east_sheet` may be required (not in starting_stock).  

Current observations and environment feedback always override this skill.