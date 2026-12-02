# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` by locating scheduled openings in model coordinates using the assembled plan and metric mosaic.

## Possible Strategies
1. Confirm `assembled_plan` and `metric_mosaic` are in the inventory (starting stock).  
2. Execute `resolve_door_positions` to generate `door_positions`.  
3. Use `publish` to submit the deliverable once `door_positions` is confirmed.  

## Retrieved Lessons
- `resolve_door_positions` directly produces `door_positions` when applied after wall-axis preparation and structural alignment.  
- `assembled_plan` (from `stitch_sheets`) and `metric_mosaic` (from `calibrate_mosaic`) are foundational inputs for this task.  
- Processing steps must be ordered to ensure valid inputs (e.g., `wall_axes` and `wall_network` must be prepared before `resolve_door_positions`).  

## Execution Checklist
1. **Check Inventory**: Confirm `assembled_plan` and `metric_mosaic` are present in the confirmed outputs.  
2. **Run Tool**: Execute `resolve_door_positions` to generate `door_positions`.  
3. **Validate Output**: Ensure `door_positions` is in the confirmed inventory.  
4. **Submit**: Call `publish` to export the deliverable.  

## Cautions
- **Input Validation**: If `assembled_plan` or `metric_mosaic` are missing, the `resolve_door_positions` step will fail.  
- **Single-Use Processing**: Do not repeat `resolve_door_positions` or any prior steps (e.g., `extrude_walls`, `cut_openings`).  
- **Environment Dependencies**: The skill assumes `assembled_plan` and `metric_mosaic` are available from the starting stock.  
- **Failure Modes**: If `door_positions` is not generated, recheck inputs or verify that wall-axis preparation (e.g., `split_intersections`, `weld_endpoints`) was completed.  

Current observations and environment feedback always override this skill.