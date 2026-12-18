# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the target workstation requirements, ensuring all required outputs are ready for use.

## Possible Strategies
1. Confirm `export_ready` is already available from starting stock.
2. Install `preview_ready` after verifying `runtime_ready` is present (already in starting stock).
3. Install `print_ready` after verifying `runtime_ready` is present.
4. Submit the work image once all required outputs are ready.

## Retrieved Lessons
- **Runtime Prerequisite**: `preview_ready` and `print_ready` require `runtime_ready` (already present in starting stock).
- **Single-Use Constraint**: Installing components with missing prerequisites voids the image. Ensure all dependencies are met before installation.
- **Prerequisite Check**: Verify `runtime_ready` is present before attempting `install_preview` or `install_print`.

## Execution Checklist
1. **Check `export_ready`**: Confirm it is present in `available_outputs` (already in starting stock).  
2. **Install `preview_ready`**:  
   - Ensure `runtime_ready` is in `available_outputs` (already present).  
   - Execute `install_preview` to produce `preview_ready`.  
3. **Install `print_ready`**:  
   - Ensure `runtime_ready` is in `available_outputs` (already present).  
   - Execute `install_print` to produce `print_ready`.  
4. **Submit Installation**:  
   - Verify `export_ready`, `preview_ready`, and `print_ready` are all in `available_outputs`.  
   - Execute `submit_installation` to finalize the work order.

## Cautions
- **Avoid Redundant Installs**: Do not install components already present in starting stock (e.g., `export_ready`).  
- **Runtime Dependency**: Ensure `runtime_ready` is available before installing `preview_ready` or `print_ready`.  
- **Work Unit Limits**: Each installation consumes 1 work unit. Confirm sufficient units (11 available) for required steps.  
- **Prerequisite Validation**: If `preview_ready` or `print_ready` fail, inspect `available_outputs` to identify missing dependencies (e.g., `layout_ready`, `raster_ready`).  

Current observations and environment feedback always override this skill.