# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut by resolving door positions, extruding walls, and cutting openings in sequence.

## Possible Strategies
1. Confirm prerequisite outputs (`assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`) are available
2. Resolve door positions using metric calibration
3. Extrude walls from footprints to create solids
4. Cut openings in wall solids using resolved door positions
5. Publish final output when all requirements are met

## Retrieved Lessons
- **dependency-fp10-r18**: Use `metric_mosaic` for opening calibration and require `resolve_door_positions` before `cut_openings`
- **dependency-fp10-r05**: Ensure `wall_solids` exists before cutting openings; `door_positions` must be pre-resolved
- **dependency-fp10-r19**: Sequential construction requires `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`

## Execution Checklist
1. **Verify prerequisites**:  
   - Confirm `assembled_plan` and `metric_mosaic` are in inventory  
   - Check `split_axes` and `wall_axes` availability  

2. **Resolve door positions**:  
   - Execute `resolve_door_positions` to generate `door_positions`  
   - Verify output is confirmed in inventory  

3. **Extrude walls**:  
   - Perform `extrude_walls` to create `wall_solids` from footprints  
   - Confirm `wall_solids` is available  

4. **Cut openings**:  
   - Run `cut_openings` using `wall_solids` and `door_positions`  
   - Ensure `walls_with_openings` appears in inventory  

5. **Final submission**:  
   - Use `inspect` to confirm `walls_with_openings` is available  
   - Execute `publish` when all requirements are met  

## Cautions
- Do not skip `resolve_door_positions` - missing door positions voids the candidate  
- Ensure `wall_solids` exists before attempting `cut_openings`  
- Monitor work units (12 available) - 4 units required for core operations  
- Verify `walls_with_openings` is the only required output for submission  
- Do not repeat completed operations - all steps are single-use  
- Check remaining calls (14 available) - 5+ calls required for full workflow  

Current observations and environment feedback always override this skill.