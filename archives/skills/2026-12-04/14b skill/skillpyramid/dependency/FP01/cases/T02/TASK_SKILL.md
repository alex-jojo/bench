# Door-Position Resolution Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Resolve door positions in model coordinates (`door_positions`) for floor-plan deliverables using pre-calibrated metrics and assembled geometry.  

## Possible Strategies  
Leverage existing wall network and axes data to locate openings through calibration and spatial analysis. Prioritize reuse of pre-validated artifacts from `starting_stock` to minimize processing calls.  

## Retrieved Lessons  
- **floor-plan-assembly-publication-workflow**: Coordinate resolution depends on assembled plan integrity and metric calibration.  
- **dependency-fp01-r10**: Requires validated wall network and split axes as prerequisites.  
- **dependency-fp01-r01**: Door position resolution needs metric calibration of east/west fragments.  

## Execution Checklist  
1. **Verify Input Availability**: Confirm `assembled_plan`, `split_axes`, and `wall_network` are in `starting_stock` (already present per task context).  
2. **Check Metric Calibration**: Ensure `east_metric` and `west_metric` are validated (already present per task context).  
3. **Execute resolve_door_positions**: Call `resolve_door_positions` with `assembled_plan` and `wall_network` as inputs to generate `door_positions`.  
4. **Publish Output**: Use `publish` only after confirming `door_positions` is in `available_outputs`.  

## Cautions  
- Avoid reprocessing calibrated metrics (`east_metric`, `west_metric`) as they are already in `starting_stock`.  
- Ensure `resolve_door_positions` is called only after `assembled_plan` and `wall_network` are confirmed.  
- Publication requires explicit confirmation of `door_positions` in inventory.  

Current observations and environment feedback always override this skill.