# Print Ready Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required output `print_ready`, ensuring all prerequisites are met and submitting once the output is confirmed.

## Possible Strategies
1. **Inspect the current state** to verify if `print_ready` is already available.
2. **Install missing components** in the correct order to fulfill dependencies for `print_ready`.
3. **Submit** once `print_ready` is confirmed.

## Retrieved Lessons
- **dependency-cu12-cu12-r13**: Install components in sequence (`runtime`, `glyph`, `font`, `raster`, `print`) to achieve `print_ready`.
- **component-installation-dependency-chain**: Ensure prerequisites are met before installation.
- **dependency-chain-execution-framework**: Follow a structured dependency order to avoid voiding the image.

## Execution Checklist
1. **Inspect** the workstation to check if `print_ready` is already available.  
   - If `print_ready` is present, submit immediately.  
   - If not, proceed to install missing components.  

2. **Install `install_font`** if `font_ready` is not in `available_outputs`.  
   - This ensures the prerequisite for `raster_ready` is met.  

3. **Install `install_raster`** if `raster_ready` is not in `available_outputs`.  
   - This fulfills the dependency for `print_ready`.  

4. **Install `install_print`** to produce `print_ready`.  
   - Confirm `print_ready` is added to `available_outputs`.  

5. **Submit** using `submit_installation` once `print_ready` is confirmed.  

## Cautions
- **Do not install a component already ready** (e.g., `runtime` or `glyph`) as it voids the image.  
- **Install only missing components** to avoid unnecessary steps.  
- **Verify prerequisites** before installation to prevent voiding.  
- **Submit only when `print_ready` is confirmed** to complete the task.  

Current observations and environment feedback always override this skill.