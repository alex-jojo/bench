# Wall Openings Sequential Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Orchestrate the sequential execution of wall extrusion, door position resolution, and opening cutting to deliver walls_with_openings.

## Possible Strategies
1. **Extrude Wall Network**: Convert `wall_network` to `wall_solids` using `extrude_walls`  
2. **Resolve Door Positions**: Use `split_axes` and `wall_axes` to determine door placements via `resolve_door_positions`  
3. **Cut Openings**: Apply `cut_openings` to `wall_solids` using `door_positions`  

## Retrieved Lessons
- **Extrusion Dependency**: `extrude_walls` is required to generate `wall_solids` before openings can be cut (dependency-fp08-r04)  
- **Positioning Sequence**: `resolve_door_positions` must occur after `split_intersections` and before `cut_openings` (dependency-fp08-r05)  
- **Inventory Validation**: Starting stock includes `wall_network` and `split_axes` to satisfy prerequisites (complete-model-assembly-chain)  

## Execution Checklist
1. **Verify Prerequisites**:  
   - Confirm `wall_network` and `split_axes` are in `available_outputs`  
   - Check `wall_solids` is not already present (avoid redundant processing)  

2. **Extrude Walls**:  
   - Execute `extrude_walls` (1 work unit)  
   - Verify `wall_solids` appears in `available_outputs`  

3. **Resolve Door Positions**:  
   - Execute `resolve_door_positions` (1 work unit)  
   - Confirm `door_positions` is in `available_outputs`  

4. **Cut Openings**:  
   - Execute `cut_openings` (1 work unit)  
   - Validate `walls_with_openings` appears in `available_outputs`  

5. **Final Submission**:  
   - Use `publish` when all required outputs (`walls_with_openings`, `assembled_plan`, `metric_mosaic`) are confirmed  

## Cautions
- **Work Unit Limit**: Total of 3 work units will be consumed (1 for each step)  
- **Prerequisite Sensitivity**: Missing any step (e.g., skipping `extrude_walls`) permanently voids the candidate  
- **Inventory Lock**: Starting stock includes `wall_network` and `split_axes` but does not contain `walls_with_openings`  
- **Tool Specificity**: `cut_openings` requires both `wall_solids` and `door_positions` as inputs  

Current observations and environment feedback always override this skill.