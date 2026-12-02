# Resolve Door Positions for Publication  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate door positions in model coordinates using existing wall network and split axes data, then finalize with publication.  

## Possible Strategies  
1. **Verify Inputs**: Confirm availability of `assembled_plan`, `split_axes`, and `wall_network` from starting stock.  
2. **Resolve Door Positions**: Execute `resolve_door_positions` to generate `door_positions` directly from wall network and split axes.  
3. **Publish Deliverable**: Use `publish` once `door_positions` is confirmed in inventory.  

## Retrieved Lessons  
- **Sequential Workflow**: From `sequential-processing-complete-floor-plan`, door resolution follows wall network construction.  
- **Dependency Prioritization**: `dependency-fp08-r19` confirms `resolve_door_positions` requires wall network and split axes, which are present in starting stock.  
- **Publication Prerequisites**: `dependency-fp08-r03` emphasizes `door_positions` as a standalone deliverable, avoiding unnecessary steps like floor slab construction.  

## Execution Checklist  
1. **Inspect Inventory**:  
   - Use `inspect` to confirm `assembled_plan`, `split_axes`, and `wall_network` are available.  
2. **Resolve Door Positions**:  
   - Execute `resolve_door_positions` (no missing inputs).  
3. **Validate Output**:  
   - Check inventory for `door_positions` after resolution.  
4. **Publish Deliverable**:  
   - Call `publish` only if `door_positions` is confirmed.  

## Cautions  
- **Input Dependency**: Requires `split_axes` and `wall_network` from starting stock; missing these invalidates the workflow.  
- **No Calibration Needed**: Avoid redundant steps like `calibrate_mosaic` or `stitch_sheets` since `assembled_plan` and `metric_mosaic` are already provided.  
- **Single-Use Tools**: Ensure `resolve_door_positions` is called once; repeating it wastes calls.  

Current observations and environment feedback always override this skill.