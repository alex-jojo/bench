# Install Export and Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components to meet the target output requirements while managing prerequisites and ensuring successful submission.

## Possible Strategies
1. Verify that `export_ready` and `preview_ready` are not already available.
2. Install required components in parallel when prerequisites are met.
3. Confirm both required outputs are available before submission.

## Retrieved Lessons
- **Prerequisite Awareness**: Use `inspect` to confirm prerequisites (e.g., `runtime_ready`, `text_ready`) are met before installing `preview_ready` (from `dependency-cu12-cu12-r11`).
- **Single-Use Constraint**: Avoid installing components with missing prerequisites to prevent voiding the image (from `dependency-cu12-cu12-r08`).
- **Target-Focused Installation**: Install only `export_ready` and `preview_ready`, as they are the required outputs (from `dependency-cu12-cu12-r08`).

## Execution Checklist
1. **Inspect Initial State**:  
   - Use `inspect` to confirm `export_ready` and `preview_ready` are not already in `available_outputs`.  
   - Verify `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` are present (starting stock).  

2. **Install Export Component**:  
   - Execute `install_export` to produce `export_ready`.  
   - Ensure `export_ready` is added to `available_outputs` after installation.  

3. **Install Preview Component**:  
   - Execute `install_preview` to produce `preview_ready`.  
   - Confirm `preview_ready` is added to `available_outputs` after installation.  

4. **Submit Installation**:  
   - Use `submit_installation` once both `export_ready` and `preview_ready` are confirmed in `available_outputs`.  

## Cautions
- **Prerequisite Checks**: Installing `preview_ready` without required components (e.g., `layout_ready`, `raster_ready`, `screen_ready`) may void the image. Ensure all dependencies are met.  
- **No Redundant Installations**: Avoid reinstalling components already in `available_outputs` to prevent voiding the image.  
- **Resource Limits**: Use remaining work units and calls efficiently, as each action consumes one call and may cost a work unit.  

Current observations and environment feedback always override this skill.