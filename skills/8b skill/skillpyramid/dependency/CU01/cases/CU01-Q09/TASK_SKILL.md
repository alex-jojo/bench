# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the workstation task requirements, ensuring all required outputs are available before submission.

## Possible Strategies
1. Verify `export_ready` is already available from starting_stock.
2. Install `preview_ready` using `install_preview` after confirming prerequisites (e.g., `layout_ready` from starting_stock).
3. Install `print_ready` using `install_print` directly as it is a required output.
4. Submit installation once all required outputs are confirmed in `available_outputs`.

## Retrieved Lessons
- **dependency-cu01-cu01-r08**: Avoid unnecessary installations; focus on required outputs (`preview_ready`, `print_ready`).  
- **dependency-cu01-cu01-r14**: Install `print_ready` directly via `install_print` since it is explicitly required.  
- **dependency-cu01-cu01-r06**: Validate prerequisites for `preview_ready` (e.g., `layout_ready` from starting_stock) before installation.  

## Execution Checklist
1. **Inspect Initial State**:  
   - Use `inspect` to confirm `export_ready` is present (from starting_stock).  
   - Verify `layout_ready` is available (from starting_stock) as a prerequisite for `preview_ready`.  

2. **Install Preview Component**:  
   - Execute `install_preview` to produce `preview_ready`.  
   - Ensure no missing prerequisites (e.g., `layout_ready` is already present).  

3. **Install Print Component**:  
   - Execute `install_print` to produce `print_ready`.  
   - Confirm no prerequisites are missing for `print_ready` (none specified in tools).  

4. **Submit Installation**:  
   - Use `submit_installation` only when `export_ready`, `preview_ready`, and `print_ready` are all in `available_outputs`.  

## Cautions
- **Prerequisite Risks**: Installing `preview_ready` without required components (e.g., `raster_ready`) may void the image. Verify all dependencies from starting_stock.  
- **Resource Limits**: Ensure sufficient work_units (11 available) and calls (13 remaining) for installations and submission.  
- **No Redundant Steps**: Avoid installing unrelated components (e.g., `install_export` is already complete).  
- **Submission Validity**: Submit only when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed in `available_outputs`.  

Current observations and environment feedback always override this skill.