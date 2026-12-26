# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using the assembled plan and metric mosaic, ensuring the output `door_positions` is confirmed in the inventory before submission.

## Possible Strategies
1. **Input Validation**: Confirm `assembled_plan` and `metric_mosaic` are available in the inventory (starting stock includes these).  
2. **Execute Tool**: Call `resolve_door_positions` to generate `door_positions`.  
3. **Output Verification**: Check that `door_positions` is produced and confirmed in `available_outputs`.  
4. **Submission**: Use `publish` only after all required artifacts are validated.  

## Retrieved Lessons
- **Direct Output**: `resolve_door_positions` directly produces `door_positions` (critical for submission).  
- **Input Context**: `metric_mosaic` and `assembled_plan` are required for accurate coordinate resolution.  
- **Workflow Dependency**: Prior steps (e.g., `stitch_sheets`, `calibrate_mosaic`) must be completed to ensure geometric alignment.  

## Execution Checklist
1. **Inspect Inventory**: Verify `assembled_plan` and `metric_mosaic` are present in `available_outputs`.  
2. **Call Tool**: Execute `resolve_door_positions` to generate `door_positions`.  
3. **Confirm Output**: Ensure `door_positions` is in `available_outputs` after the tool completes.  
4. **Publish**: Use `publish` only when `door_positions` and other required artifacts (e.g., `walls_with_openings`) are confirmed.  

## Cautions
- **Input Availability**: Skip `resolve_door_positions` if `assembled_plan` or `metric_mosaic` are missing.  
- **Single-Use Constraint**: Reusing `resolve_door_positions` after it completes voids the candidate.  
- **Submission Failure**: If `door_positions` is missing, `publish` will fail, requiring re-execution of the tool.  
- **Resource Management**: Each tool call consumes one work unit; monitor remaining calls and work units.  

Current observations and environment feedback always override this skill.