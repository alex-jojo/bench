# Resolve Scheduled Door Positions  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Resolve door positions in model coordinates (`door_positions`) for a floor plan with calibrated fragments (`east_metric`, `west_metric`).  

## Possible Strategies  
Assemble drawing fragments, extract structural axes, process intersections, form wall networks, then locate scheduled openings in model coordinates.  

## Retrieved Lessons  
- **dependency-fp01-r07**: Resolving door positions requires structural context (e.g., `assembled_plan`, `split_axes`).  
- **dependency-fp01-r13**: Coordinates depend on assembled plan geometry (`wall_network` must be complete).  
- **floor-plan-assembly-publication-workflow**: Workflow requires sequential assembly steps (stitching, axis extraction, splitting, welding).  

## Execution Checklist  
1. **Stitch Fragments**: Use `stitch_sheets` to combine `east_metric` and `west_metric` into `assembled_plan`.  
2. **Extract Axes**: Run `extract_wall_axes` on `assembled_plan` to produce `wall_axes`.  
3. **Split Intersections**: Apply `split_intersections` to `wall_axes` to generate `split_axes`.  
4. **Form Wall Network**: Use `weld_endpoints` on `split_axes` to create `wall_network`.  
5. **Resolve Door Positions**: Execute `resolve_door_positions` using `wall_network` to produce `door_positions`.  
6. **Confirm Output**: Verify `door_positions` is in `available_outputs` before calling `publish`.  

## Cautions  
- Requires `assembled_plan` before resolving positions.  
- Wall network must be complete before resolving openings.  
- Cannot reuse partial or incomplete structural data (e.g., missing `split_axes` or `wall_network`).  

Current observations and environment feedback always override this skill.