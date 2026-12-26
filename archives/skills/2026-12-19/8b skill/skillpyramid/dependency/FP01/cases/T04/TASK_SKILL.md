# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding wall networks into solids, resolving door positions from split axes, and cutting openings in wall solids.

## Possible Strategies
1. **Extrude Walls**: Convert the existing wall_network into full-height wall_solids using `extrude_walls`.
2. **Resolve Door Positions**: Use the available split_axes to determine door positions via `resolve_door_positions`.
3. **Cut Openings**: Apply resolved door positions to wall_solids to produce `walls_with_openings` via `cut_openings`.
4. **Publish**: Finalize the deliverable using `publish` once all requirements are met.

## Retrieved Lessons
- **Extrusion Requirement**: `walls_with_openings` depends on `wall_solids` (dependency-fp01-r11).  
- **Sequential Processing**: Wall extrusion must precede door positioning and opening cuts (hierarchical-model-completion-workflow).  
- **Split Axes Utilization**: `split_axes` from starting_stock enables door position resolution without additional calibration steps.  

## Execution Checklist
- **Check wall_solids**: If missing, execute `extrude_walls` (cost: 1 work unit).  
- **Check door_positions**: If missing, execute `resolve_door_positions` (cost: 1 work unit).  
- **Check walls_with_openings**: If missing, execute `cut_openings` (cost: 1 work unit).  
- **Publish**: Only invoke `publish` when `walls_with_openings` is confirmed in inventory.  

## Cautions
- **Resource Limits**: Extruding walls and cutting openings consume 2 work units; ensure remaining_work_units ≥ 2 before starting.  
- **Prerequisite Dependencies**: `extrude_walls` requires `wall_network` (already in starting_stock).  
- **No Repeats**: Avoid reusing completed tools like `split_intersections` or `weld_endpoints` as inputs.  
- **Order Sensitivity**: Skipping `resolve_door_positions` will prevent valid `cut_openings` execution.  

Current observations and environment feedback always override this skill.