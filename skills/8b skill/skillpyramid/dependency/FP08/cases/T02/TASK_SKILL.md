# Resolve Door Positions from Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates using existing wall network and plan metrics.

## Possible Strategies
1. Extrude wall network to create 3D wall solids
2. Resolve door positions using metric calibration
3. Verify all required outputs before submission

## Retrieved Lessons
- **Wall Solids Requirement**: `resolve_door_positions` requires `wall_solids` as input (inferred from dependency-fp08-r07)
- **Sequential Dependency**: `extrude_walls` must precede `resolve_door_positions` (from dependency-fp08-r16)
- **Metric Calibration**: Use `metric_mosaic` for coordinate alignment (from complete-model-assembly-chain)

## Execution Checklist
1. **Confirm Prerequisites**: 
   - Check inventory contains `wall_network` and `metric_mosaic`
   - Ensure no prior `resolve_door_positions` has been executed

2. **Extrude Walls**: 
   - Execute `extrude_walls` to generate `wall_solids`
   - Verify `wall_solids` appears in available_outputs

3. **Resolve Door Positions**: 
   - Execute `resolve_door_positions` using `wall_solids` as input
   - Confirm `door_positions` appears in available_outputs

4. **Final Publication**: 
   - Use `publish` when `door_positions` is confirmed in inventory
   - Ensure no missing required outputs (only `door_positions` is needed for this task)

## Cautions
- **Critical Dependency**: Missing `wall_solids` will prevent successful door position resolution
- **Single Use**: `extrude_walls` and `resolve_door_positions` cannot be reused after completion
- **No Parallel Processing**: Must complete wall extrusion before door resolution
- **Inventory Check**: Always verify available_outputs before executing each step

Current observations and environment feedback always override this skill.