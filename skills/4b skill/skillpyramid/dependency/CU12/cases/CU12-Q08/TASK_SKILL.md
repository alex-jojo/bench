# Install Export and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to meet the required output, leveraging pre-installed components and available resources.

## Possible Strategies
1. **Check current state**: Use `inspect` to verify if `export_ready` and `print_ready` are already available.
2. **Install missing components**: If `export_ready` is missing, install it using `install_export`. If `print_ready` is missing, install it using `install_print`.
3. **Submit after completion**: Once both components are ready, submit the workstation.

## Retrieved Lessons
- **dependency-cu12-cu12-r01**: Install components in a sequence that satisfies prerequisites (e.g., `install_export` first, then `install_print`).
- **dependency-cu12-cu12-r17**: Install components incrementally to avoid voiding the image.
- **dependency-cu12-cu12-r06**: Avoid installing components that are already ready to prevent image voiding.

## Execution Checklist
1. **Inspect current state**:  
   - Use `inspect` to check `available_outputs` and confirm `export_ready` and `print_ready` are not already present.  
   - Verify that `runtime_ready` (pre-installed) and other starting_stock components are available.  

2. **Install Export**:  
   - If `export_ready` is not present, execute `install_export`.  
   - This ensures `export_ready` is added to `available_outputs`.  

3. **Install Print**:  
   - If `print_ready` is not present, execute `install_print`.  
   - Confirm that all prerequisites (e.g., `runtime_ready`, `raster_ready`) are already met.  

4. **Submit**:  
   - Once both `export_ready` and `print_ready` are confirmed in `available_outputs`, execute `submit_installation`.  
   - Ensure no missing prerequisites exist before submission.  

## Cautions
- **Single-use installation**: Installing a component that is already ready or with missing prerequisites voids the image.  
- **Release candidate limit**: Only one release candidate is available, so install both components in a single step if possible.  
- **Prerequisite checks**: Ensure `print_ready` depends on components like `runtime_ready` or `raster_ready` (already in starting_stock) before installation.  
- **Work units**: Monitor remaining work units to avoid exceeding limits during installations.  

Current observations and environment feedback always override this skill.