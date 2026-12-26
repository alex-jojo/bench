# Install Preview, Print, and Export Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to meet the target workstation configuration, ensuring all required outputs (export_ready, preview_ready, print_ready) are available before submission.

## Possible Strategies
Install missing components in sequence while respecting prerequisites, then submit the completed image. Use the `install_screen` tool as a prerequisite for `preview_ready`, followed by `install_preview` and `install_print`.

## Retrieved Lessons
- **Sequential Dependency Chain**: Install prerequisites in order to avoid voiding the image (e.g., `install_screen` before `install_preview`).
- **Independent Installations**: `install_print` can be performed independently if no prerequisites are missing.
- **Work Unit Management**: Each installation consumes one work unit; ensure sufficient units remain for submission.

## Execution Checklist
1. **Check Available Outputs**: Confirm `export_ready` is present (from starting_stock).  
2. **Install Screen**: Execute `install_screen` to produce `screen_ready` (required for `preview_ready`).  
3. **Install Preview**: Execute `install_preview` to produce `preview_ready`.  
4. **Install Print**: Execute `install_print` to produce `print_ready`.  
5. **Submit**: Call `submit_installation` only when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are in `available_outputs`.  

## Cautions
- **No Duplicate Installations**: Avoid reinstalling components already in `starting_stock` (e.g., `export_ready`).  
- **Prerequisite Validation**: Ensure `screen_ready` is installed before `preview_ready` to prevent image voiding.  
- **Work Unit Limits**: Confirm `work_units` remain sufficient after installations (initial: 11, consumes 3 units).  
- **Submission Only When Ready**: Submit only after all required outputs are confirmed in `available_outputs`.  

Current observations and environment feedback always override this skill.