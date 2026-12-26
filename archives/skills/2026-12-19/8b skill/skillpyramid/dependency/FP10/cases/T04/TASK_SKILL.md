# Extrude Walls and Cut Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by extruding walls from networked footprints and cutting openings based on resolved door positions.

## Possible Strategies
1. Verify `wall_network` and `split_axes` are available for door position calculation
2. Execute `extrude_walls` to create solid wall structures
3. Resolve door positions using metric calibration and axis splits
4. Cut openings in wall solids based on resolved door positions

## Retrieved Lessons
- **Mandatory sequencing**: `extrude_walls` must precede `cut_openings` (from `extrude-walls-before-cut-openings`)
- **Core operation pattern**: Use `extrude_and_cut` for wall extrusion and opening cuts (from `extrude-and-cut`)
- **Door position resolution**: Integrate wall network data for accurate positioning (from `dependency-fp10-r01`)

## Execution Checklist
1. **Verify prerequisites**: Confirm `wall_network` and `split_axes` are in `available_outputs`  
2. **Resolve door positions**:  
   - Use `resolve_door_positions` with `wall_network` and `split_axes`  
3. **Extrude walls**:  
   - Execute `extrude_walls` to generate `wall_solids` from `wall_network`  
4. **Cut openings**:  
   - Apply `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`  
5. **Final validation**:  
   - Confirm `walls_with_openings` appears in `available_outputs`  
   - Use `inspect` to verify resource availability  
   - Execute `publish` when all requirements are met  

## Cautions
- **Dependency chain**: Requires `wall_network` and `split_axes` from starting stock  
- **Single-use constraint**: Repeating `cut_openings` or using it with missing inputs voids the candidate  
- **Metric calibration**: Ensure `metric_mosaic` is validated before door position resolution  
- **Resource limits**: Monitor `work_units` (12 available) and `remaining_calls` (14)  

Current observations and environment feedback always override this skill.