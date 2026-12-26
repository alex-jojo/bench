# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to meet the target output requirements, leveraging existing prerequisites from the starting stock.

## Possible Strategies
1. Verify that Preview and Print components are not already installed
2. Install Preview using `install_preview` tool
3. Install Print using `install_print` tool
4. Confirm both required outputs are ready
5. Submit the completed installation

## Retrieved Lessons
- **Prerequisite Validation**: The starting stock includes `runtime_ready`, `font_ready`, `text_ready`, `layout_ready`, `screen_ready`, etc., which are likely prerequisites for both Preview and Print. These are already available, so direct installation is valid.
- **Single-Use Constraint**: Installing already-ready components or missing prerequisites voids the image. Ensure both `preview_ready` and `print_ready` are explicitly installed.
- **Resource Management**: With 11 work units available, installing two components (each costing 1 unit) leaves sufficient units for submission.

## Execution Checklist
1. **Check Availability**: Confirm `preview_ready` and `print_ready` are not already in `available_outputs`  
2. **Install Preview**: Execute `install_preview` to produce `preview_ready`  
3. **Install Print**: Execute `install_print` to produce `print_ready`  
4. **Verify Outputs**: Confirm `preview_ready` and `print_ready` are in `available_outputs`  
5. **Submit Installation**: Call `submit_installation` when both outputs are confirmed  

## Cautions
- **Prerequisite Risk**: If any required prerequisites for Preview/Print are missing, installation will fail. Verify all dependencies are met.  
- **Duplicate Installation**: Avoid reinstalling components already in `available_outputs` to prevent image voiding.  
- **Work Unit Limits**: Ensure sufficient work units (minimum 2 units required for this task).  
- **Submission Dependency**: Submission only succeeds when both `preview_ready` and `print_ready` are explicitly produced.  

Current observations and environment feedback always override this skill.