# Install Preview and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components when their prerequisites are met and submit the work order once both outputs are ready.

## Possible Strategies
Install the Preview component first to satisfy the Print component's prerequisite, then install Print. Verify all dependencies from starting_stock are available before proceeding.

## Retrieved Lessons
- **Runtime Dependency**: `preview_ready` requires `runtime_ready` (already in starting_stock).
- **Sequential Installation**: `print_ready` depends on `preview_ready`, so install Preview first.
- **Prerequisite Checks**: Ensure `layout_ready` and `raster_ready` (already in starting_stock) are available before installing Preview.

## Execution Checklist
1. **Check Preview Availability**: Confirm `preview_ready` is not in `available_outputs`.  
2. **Install Preview**: Execute `install_preview` to produce `preview_ready`.  
3. **Check Print Availability**: Confirm `print_ready` is not in `available_outputs`.  
4. **Install Print**: Execute `install_print` to produce `print_ready`.  
5. **Submit Installation**: Call `submit_installation` when both `preview_ready` and `print_ready` are in `available_outputs`.

## Cautions
- **No Redundant Installations**: Avoid installing components already in `available_outputs` (e.g., `runtime_ready`, `layout_ready`, `raster_ready`).  
- **Work Unit Limits**: Monitor `work_units` (11 available) for installation steps.  
- **Prerequisite Order**: Always install `preview_ready` before `print_ready` to avoid voiding the image.  
- **Submission Only When Ready**: Submit only after both outputs are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.