# Deliver Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut by sequentially extruding walls from footprints, resolving door positions, and cutting openings using calibrated metrics.

## Possible Strategies
1. **Build Wall Footprints**: Construct wall footprints from source_sheets to establish structural base.
2. **Extrude Walls**: Generate full-height wall solids from footprints.
3. **Resolve Door Positions**: Locate openings using scheduled door data.
4. **Cut Openings**: Execute openings in wall solids based on resolved positions.
5. **Submit**: Finalize delivery once all prerequisites are met.

## Retrieved Lessons
- **Cut Openings After Extruding Walls** (dependency-fp03-r17): `cut_openings` requires `wall_solids` from `extrude_walls`.
- **Sequential Processing** (dependency-fp03-r18): Validated workflow prioritizes wall structure before openings.
- **Integrated Workflow** (complete-architectural-model-assembly): Ensures all dependencies (walls, doors, metrics) are systematically addressed.

## Execution Checklist
1. **Confirm Inputs**: Ensure `source_sheets` and `west_metric` are in `available_outputs`.  
2. **Build Wall Footprints**:  
   - Use `build_wall_footprints` to create `wall_footprints` from `source_sheets`.  
3. **Extrude Walls**:  
   - Execute `extrude_walls` to produce `wall_solids` from `wall_footprints`.  
4. **Resolve Door Positions**:  
   - Run `resolve_door_positions` to generate `door_positions` for openings.  
5. **Cut Openings**:  
   - Apply `cut_openings` using `wall_solids` and `door_positions` to create `walls_with_openings`.  
6. **Submit**:  
   - Use `publish` only if `walls_with_openings` is confirmed in inventory.  

## Cautions
- **Prerequisite Dependencies**: Missing `wall_solids` or `door_positions` voids the candidate.  
- **Work Unit Limits**: Ensure sufficient work units (12 available) for all operations.  
- **No Repeats**: Avoid redundant steps like recalibrating fragments or rebuilding footprints.  
- **Order Sensitivity**: Skipping `extrude_walls` before `cut_openings` or `resolve_door_positions` fails the task.  

Current observations and environment feedback always override this skill.