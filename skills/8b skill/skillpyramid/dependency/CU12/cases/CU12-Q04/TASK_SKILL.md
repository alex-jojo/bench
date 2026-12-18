# Install Print and Submit Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to produce `print_ready` and submit the workstation when all required outputs are available.

## Possible Strategies
Install the `print_ready` component directly since prerequisites like `runtime_ready`, `font_ready`, `text_ready`, and `glyph_ready` are already in `available_outputs` from the starting stock. Submit once `print_ready` is confirmed.

## Retrieved Lessons
- **Prerequisite Validation**: Ensure no missing dependencies before installing `print_ready` (as seen in `dependency-cu12-cu12-r13`). 
- **Single-Use Constraint**: Avoid redundant installations (as enforced in `install-glyph`). 
- **Submission Condition**: Submit only when `print_ready` is explicitly present in `available_outputs` (as validated in `dependency-cu12-cu12-r19`).

## Execution Checklist
1. **Inspect Available Outputs**: Confirm `runtime_ready`, `font_ready`, `text_ready`, `glyph_ready`, and `raster_ready` are in `available_outputs` (starting stock includes these).  
2. **Install Print Component**: Execute `install_print` to produce `print_ready`.  
3. **Submit Installation**: Call `submit_installation` once `print_ready` is confirmed in `available_outputs`.  

## Cautions
- **Prerequisite Check**: If `print_ready` requires additional components not in starting stock, install them first (e.g., `layout_ready` or `preview_ready`).  
- **Work Unit Management**: Use 1 work unit for `install_print` (11 remaining).  
- **No Redundant Actions**: Do not reinstall existing components like `font_ready` or `glyph_ready`.  

Current observations and environment feedback always override this skill.