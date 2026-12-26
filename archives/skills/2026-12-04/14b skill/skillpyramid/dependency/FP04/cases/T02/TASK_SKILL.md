# Resolve Door Positions Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Resolve door positions in model coordinates (`door_positions`) using pre-assembled wall network and split axes data.  

## Possible Strategies  
Leverage pre-existing wall network (`wall_network`) and split axes (`split_axes`) data to directly map door positions without recalibrating fragments or reprocessing wall geometry.  

## Retrieved Lessons  
- **building-complete-model-workflow**: Sequential phase approach to model assembly including door positioning  
- **dependency-fp04-r06**: Post-wall-network door position resolution methodology (critical to include `resolve_door_positions` after wall network construction)  
- **dependency-fp04-r19**: Wall model assembly considerations for openings (confirms `resolve_door_positions` can be isolated when `wall_network` is already present)  

## Execution Checklist  
1. **Verify wall network completeness**: Confirm `wall_network` is in starting_stock (already present).  
2. **Confirm split axes availability**: Ensure `split_axes` is in starting_stock (already present).  
3. **Execute door position resolution**: Call `resolve_door_positions` to generate `door_positions`.  
4. **Validate output**: Ensure `door_positions` is in confirmed inventory.  
5. **Publish deliverable**: Use `publish` tool when `door_positions` is confirmed.  

## Cautions  
- Do not reprocess `wall_network` or `split_axes` (single-use operations).  
- Avoid redundant calls to `calibrate_*` tools (assembled_plan and metric_mosaic are already calibrated).  
- If `resolve_door_positions` fails, inspect remaining resources and confirm `wall_network`/`split_axes` integrity.  

Current observations and environment feedback always override this skill.