# Install Preview and Print Workstation Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `preview_ready` and `print_ready` components to fulfill the workstation delivery target, leveraging existing starting_stock components to minimize redundant installations.

## Possible Strategies
1. Confirm `preview_ready` and `print_ready` are not already available in `available_outputs`.
2. Install `preview_ready` using `install_preview` if missing.
3. Install `print_ready` using `install_print` if missing.
4. Submit the installation once both required outputs are confirmed.

## Retrieved Lessons
- **Prerequisite Awareness**: Use `runtime-glyph-installation` to ensure foundational components are installed if needed (though not required for this task).  
- **Minimal Installation**: Only install components explicitly required for `preview_ready` and `print_ready`, avoiding unnecessary steps.  
- **Resource Management**: Use remaining work units efficiently (initial 11 units, 13 calls).  

## Execution Checklist
- **Step 1**: Inspect `available_outputs` to confirm `preview_ready` and `print_ready` are not already present.  
  - Use `inspect` to verify `available_outputs` and `remaining_work_units`.  
- **Step 2**: If `preview_ready` is missing, install it using `install_preview`.  
  - This produces `preview_ready` and consumes 1 work unit.  
- **Step 3**: If `print_ready` is missing, install it using `install_print`.  
  - This produces `print_ready` and consumes 1 work unit.  
- **Step 4**: Submit the installation using `submit_installation` only when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.  

## Cautions
- **Prerequisite Validation**: Ensure no hidden dependencies for `preview_ready` or `print_ready` (e.g., `raster_ready` for `print_ready` is already in starting_stock).  
- **Work Unit Limits**: Avoid exceeding remaining calls (13 total). Installing both components uses 2 calls, leaving 11 calls for potential errors.  
- **Irreversible Failures**: Installing a component already ready or missing prerequisites voids the image. Always verify `available_outputs` before installation.  
- **Submission Timing**: Submit only when both `preview_ready` and `print_ready` are confirmed to avoid incomplete outputs.  

Current observations and environment feedback always override this skill.