# Preview Installation and Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component (`preview_ready`) and submit the workstation when all required outputs are available, ensuring prerequisite components are installed to avoid irreversible failures.

## Possible Strategies
1. **Prerequisite Verification**: Confirm `layout_ready` (already in starting stock) and `raster_ready` (not in starting stock) are installed.
2. **Install Missing Dependencies**: Install `raster_ready` if not already available.
3. **Install Preview**: Execute `install_preview` to produce `preview_ready`.
4. **Submission**: Call `submit_installation` only when `preview_ready` is confirmed in `available_outputs`.

## Retrieved Lessons
- **Dependency Validation**: From `component-installation-dependency-verification`, ensure all prerequisites are installed before attempting `preview_ready` to avoid voiding the image.
- **Prerequisite Chain**: From `dependency-cu12-cu12-r12`, `preview_ready` requires `layout_ready` and `raster_ready`. Since `layout_ready` is in starting stock, `raster_ready` must be installed first.
- **Irreversible Failures**: From `install-component-with-dependency-verification`, installing `preview` without required dependencies permanently voids the image.

## Execution Checklist
1. **Check Available Outputs**:  
   - Use `inspect` to verify `raster_ready` is not in `available_outputs`.  
   - If `raster_ready` is missing, proceed to install it.  

2. **Install Raster Component**:  
   - Execute `install_raster` to produce `raster_ready`.  
   - Confirm `raster_ready` is added to `available_outputs` after installation.  

3. **Install Preview Component**:  
   - Execute `install_preview` to produce `preview_ready`.  
   - Validate `preview_ready` is now in `available_outputs` and no prerequisites are missing.  

4. **Submit Workstation**:  
   - Call `submit_installation` only when `preview_ready` is explicitly in `available_outputs` and all required outputs are fulfilled.  

## Cautions
- **Missing Prerequisites**: Installing `preview` without `raster_ready` voids the image. Always verify dependencies before installation.  
- **Resource Limits**: Ensure sufficient work units (11 available) for installations and submission.  
- **Submission Conditions**: Submit only when `preview_ready` is confirmed; premature submission fails the task.  
- **Irreversible Actions**: Avoid redundant installations (e.g., reinstalling `raster` if already available) to prevent image voidance.  

Current observations and environment feedback always override this skill.