# Preview and Print Submission Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Submit the workstation when Preview and Print components are already installed in starting_stock, ensuring no redundant installations occur.

## Possible Strategies
1. Verify `preview_ready` and `print_ready` are present in `starting_stock`
2. Confirm remaining work units and calls are sufficient for submission
3. Execute `submit_installation` when all prerequisites are met

## Retrieved Lessons
- **component-installation-sequence-print-readiness**: Use prerequisite validation logic to confirm `print_ready` is available
- **dependency-cu03-cu03-r05**: Avoid redundant installations that could void the image
- **component-installation-prerequisite-validation**: Always inspect `available_outputs` before installation

## Execution Checklist
- **Inspect Available Outputs**: Confirm `preview_ready` and `print_ready` are in `starting_stock` using `inspect`  
- **Check Resources**: Verify `work_units` ≥ 0 and `remaining_calls` ≥ 1 for submission  
- **Submit Installation**: Execute `submit_installation` when all required outputs are confirmed  

## Cautions
- **No Redundant Installations**: Reinstalling `preview` or `print` components would void the image  
- **Single-Use Rule**: Submission must occur only when both `preview_ready` and `print_ready` are confirmed  
- **Resource Limits**: Ensure sufficient work units (current: 11) and calls (current: 13) before submission  

Current observations and environment feedback always override this skill.