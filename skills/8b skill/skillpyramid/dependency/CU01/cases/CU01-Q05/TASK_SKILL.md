# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components on a workstation to meet the target output requirements, ensuring minimal calls and proper dependency validation.

## Possible Strategies
1. **Dependency Validation**: Confirm prerequisites for `preview_ready` and `print_ready` using starting_stock and available tools.
2. **Sequential Installation**: Install required components in an order that satisfies dependencies without unnecessary steps.
3. **Submission**: Submit the installation only when both `preview_ready` and `print_ready` are confirmed.

## Retrieved Lessons
- **Dependency Chain**: Install `raster_ready` before `print_ready` (as inferred from `print` requiring `raster`).
- **Avoid Redundant Installations**: Do not install unrelated components like `export` or `layout` unless explicitly required.
- **Prerequisite Checks**: Ensure all dependencies are met before installing `preview` or `print`.

## Execution Checklist
1. **Check Initial State**:  
   - Confirm `font_ready`, `glyph_ready`, and `runtime_ready` are available from starting_stock.  
   - Verify `raster_ready` is not present (requires installation).  

2. **Install Raster**:  
   - Execute `install_raster` to produce `raster_ready` (prerequisite for `print`).  
   - Use 1 work unit.  

3. **Install Print**:  
   - Execute `install_print` after `raster_ready` is confirmed.  
   - Use 1 work unit.  

4. **Install Preview**:  
   - Execute `install_preview` after `raster_ready` is confirmed (assumed prerequisite).  
   - Use 1 work unit.  

5. **Submit Installation**:  
   - Confirm `preview_ready` and `print_ready` are in `available_outputs`.  
   - Execute `submit_installation` to finalize the task.  

## Cautions
- **Prerequisite Failures**: Installing `preview` or `print` without required dependencies (e.g., `raster`) will void the image.  
- **Work Unit Limits**: Only 11 work units are available; avoid unnecessary installations.  
- **Order Sensitivity**: Installing components out of dependency order risks failure.  
- **No Resource Exhaustion**: Ensure calls and work units are sufficient for all steps.  

Current observations and environment feedback always override this skill.