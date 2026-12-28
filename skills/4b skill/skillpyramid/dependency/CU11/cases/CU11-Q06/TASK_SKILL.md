# Install Export, Preview, and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to achieve the required outputs (`export_ready`, `preview_ready`, `print_ready`) for the workstation.

## Possible Strategies
1. **Check Available Outputs**: Confirm which components are already ready (e.g., `font_ready`, `glyph_ready`, `runtime_ready`).  
2. **Install Missing Components**: Install `install_export`, `install_preview`, and `install_print` in sequence, ensuring no prerequisites are missing.  
3. **Submit**: Finalize the task by submitting the work image once all required outputs are confirmed ready.

## Retrieved Lessons
- **Component Installation Order**: Use `install_runtime` first (already ready) to ensure prerequisites for other components are met.  
- **Prerequisite Checks**: Ensure `install_preview` and `install_print` are installed only when their dependencies (e.g., `layout_ready`, `export_ready`) are available.  
- **Single-Use Constraint**: Avoid reinstalling components already ready to prevent voiding the image.

## Execution Checklist
1. **Inspect Current State**:  
   - Use `inspect` to verify available outputs (`font_ready`, `glyph_ready`, `runtime_ready`) and remaining resources.  
   - Confirm `export_ready`, `preview_ready`, and `print_ready` are not already ready.  

2. **Install Export**:  
   - Execute `install_export` to produce `export_ready`.  
   - Verify `export_ready` is added to `available_outputs`.  

3. **Install Preview**:  
   - Execute `install_preview` to produce `preview_ready`.  
   - Ensure no missing prerequisites (e.g., `layout_ready`, `export_ready`) are present.  

4. **Install Print**:  
   - Execute `install_print` to produce `print_ready`.  
   - Confirm `print_ready` is added to `available_outputs`.  

5. **Submit**:  
   - Use `submit_installation` to finalize the task when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are ready.  

## Cautions
- **Dependency Failures**: If `install_preview` fails (e.g., due to missing prerequisites), recheck the available outputs and install required dependencies (e.g., `layout_ready`).  
- **Work Unit Management**: Track remaining work units to avoid exceeding limits during installation.  
- **Avoid Redundancy**: Do not install components already ready (e.g., `runtime_ready`) to prevent voiding the image.  

Current observations and environment feedback always override this skill.