# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates using the assembled drawing fragments and pre-calibrated outputs.

## Possible Strategies
1. Confirm the presence of `assembled_plan` and `metric_mosaic` in the inventory (required inputs for `resolve_door_positions`).  
2. Directly apply the `resolve_door_positions` tool to generate `door_positions` as the output.  
3. Validate that `door_positions` is confirmed in the inventory before proceeding to submission.

## Retrieved Lessons
- **resolve_door_positions**: Directly generates `door_positions` when applied to pre-calibrated inputs like `assembled_plan` and `metric_mosaic`.  
- **floor-plan-sequential-construction**: Emphasizes that `resolve_door_positions` must follow axis refinement steps (e.g., `split_intersections`, `weld_endpoints`) to ensure accurate inputs.  
- **dependency-fp08-r01**: Confirms that `resolve_door_positions` is the only tool producing `door_positions`, and its failure voids the deliverable.  

## Execution Checklist
- **State Check**: Ensure `assembled_plan` and `metric_mosaic` are confirmed in `available_outputs`.  
- **Action**: Call `resolve_door_positions` with the available inputs.  
- **Verification**: Confirm `door_positions` is added to `available_outputs` and meets the deliverable specifications.  
- **Final Check**: If `door_positions` is confirmed, proceed to `publish`; otherwise, re-evaluate input dependencies.  

## Cautions
- **Single-Use Rule**: `resolve_door_positions` can only be applied once. Repeating it voids the candidate.  
- **Input Dependency**: Missing `assembled_plan` or `metric_mosaic` prevents successful execution.  
- **Submission Requirement**: `publish` can only be called when all artifacts (including `door_positions`) are confirmed in the inventory.  
- **Environment Override**: Current observations and feedback always override this skill’s steps.  

Current observations and environment feedback always override this skill.