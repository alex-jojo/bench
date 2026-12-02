# Install Export and Print for Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to meet the required outputs, using available resources efficiently.

## Possible Strategies
1. **Inspect** the current state to confirm no prerequisites exist.  
2. **Install Export** directly since it produces `export_ready` without dependencies (as per `dependency-cu07-cu07-r01`).  
3. **Install Print** after Export, as `print_ready` is achievable via `install_print` (per `dependency-cu07-cu07-r13`).  
4. **Submit** once both outputs are confirmed ready.

## Retrieved Lessons
- **Direct Installation**: `install_export` directly produces `export_ready` without requiring other components (confirmed by `dependency-cu07-cu07-r01`).  
- **Targeted Installation**: `install_print` is sufficient for `print_ready`, as shown in the trajectory (from `dependency-cu07-cu07-r13`).  
- **Resource Management**: Install only necessary components to avoid voiding the image (from `dependency-cu07-cu07-r06`).  

## Execution Checklist
1. **Inspect** the work image to verify no prerequisites are missing.  
2. **Install Export** using `install_export` (produces `export_ready`).  
3. **Install Print** using `install_print` (produces `print_ready`).  
4. **Submit** via `submit_installation` when both outputs are confirmed ready.  

## Cautions
- **Single-Use Installations**: Reinstalling a ready component (e.g., `export_ready` or `print_ready`) voids the image.  
- **Resource Constraints**: Use the 1 release candidate and 11 work units efficiently. Install only required components.  
- **Prerequisite Checks**: Ensure no hidden dependencies exist for `install_print` (e.g., `runtime_ready` or `font_ready`).  

Current observations and environment feedback always override this skill.