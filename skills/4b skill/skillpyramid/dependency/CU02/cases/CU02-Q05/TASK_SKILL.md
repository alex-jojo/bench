# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to meet the required outputs of `preview_ready` and `print_ready`, ensuring the workstation is functional with minimal calls and resources.

## Possible Strategies
1. **Inspect the current state** to verify if `preview_ready` and `print_ready` are already available.  
2. **Install missing components** in any order (Preview first, then Print, or vice versa) if they are not ready.  
3. **Submit the work order** only when both required outputs are confirmed as ready.  

## Retrieved Lessons
- **Component Installation Pattern**: Use sequential installation logic to ensure no missing prerequisites.  
- **Starting Stock Check**: Avoid reinstalling components already in `starting_stock` (e.g., `font_ready`, `glyph_ready`, `runtime_ready`).  
- **Single-Use Installation**: Install only components that are not already ready and have no missing prerequisites.  

## Execution Checklist
1. **Inspect the workstation** to confirm the current state of `preview_ready` and `print_ready`.  
2. **Install Preview** if `preview_ready` is not already present:  
   - Command: `install_preview`  
   - Verify `preview_ready` is added to `available_outputs`.  
3. **Install Print** if `print_ready` is not already present:  
   - Command: `install_print`  
   - Verify `print_ready` is added to `available_outputs`.  
4. **Submit the work order** once both `preview_ready` and `print_ready` are confirmed in `available_outputs`.  

## Cautions
- **Do not reinstall components** already in `starting_stock` (e.g., `font_ready`, `glyph_ready`, `runtime_ready`).  
- **Check prerequisites** before installing any component to avoid voiding the image.  
- **Submit only when both required outputs are ready** to avoid invalid submissions.  
- **Monitor work units** to ensure installations are performed within the available resources.  

Current observations and environment feedback always override this skill.