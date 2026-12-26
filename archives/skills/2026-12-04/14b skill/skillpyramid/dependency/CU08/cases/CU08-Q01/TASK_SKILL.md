# Export and Preview Installation Framework  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Install the Export and Preview components on a workstation with minimal calls, ensuring dependencies are met and avoiding image voiding.  

## Possible Strategies  
1. **Inspect** the current state to identify missing dependencies for Export and Preview.  
2. **Install required dependencies** in the correct sequence (e.g., runtime → glyph → font → text → screen for Preview).  
3. **Install Export and Preview** only if not already ready.  
4. **Submit** when both `export_ready` and `preview_ready` are explicitly listed in `available_outputs`.  

## Retrieved Lessons  
- **prerequisite-validation-sequential-dependency-management**: Validate dependencies before installation to avoid irreversible failures.  
- **dependency-cu08-cu08-r11**: Preview installation may require sequential dependencies like `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and potentially `screen_ready`.  
- **component-installation-prerequisite-management**: Use shared validation logic to ensure prerequisites are installed before target components.  

## Execution Checklist  
1. **Inspect** the current `available_outputs` and remaining resources to confirm which components are already ready (e.g., `font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`).  
2. **Check for Export prerequisites**:  
   - If `export_ready` is not present, validate if `layout_ready` or other unlisted prerequisites are required (via `inspect`).  
   - Install missing prerequisites (e.g., `install_layout`) before attempting `install_export`.  
3. **Install Export**: Use `install_export` if `export_ready` is not already present.  
4. **Check for Preview prerequisites**:  
   - If `preview_ready` is not present, validate if `screen_ready` or other dependencies are required (via `inspect`).  
   - Install missing prerequisites (e.g., `install_screen`) before attempting `install_preview`.  
5. **Install Preview**: Use `install_preview` if `preview_ready` is not already present.  
6. **Submit**: Use `submit_installation` only when both `export_ready` and `preview_ready` are explicitly listed in `available_outputs`.  

## Cautions  
- **Dependency violations**: Installing `export_ready` or `preview_ready` without verified prerequisites will void the image. Always validate dependencies via `inspect` first.  
- **Redundant installations**: Reinstalling components already marked as ready (e.g., `font_ready`, `runtime_ready`) will void the image.  
- **Work unit constraints**: Ensure sufficient `work_units` remain before installation attempts (current resource: 11 units).  
- **Submission timing**: Submit only when both `export_ready` and `preview_ready` are explicitly confirmed in `available_outputs`.  

Current observations and environment feedback always override this skill.