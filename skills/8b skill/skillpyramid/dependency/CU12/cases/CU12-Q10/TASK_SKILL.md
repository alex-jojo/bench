# Install Preview Component for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve `preview_ready` and submit the workstation when complete.

## Possible Strategies
Install the `preview_ready` component directly after verifying prerequisites from `available_outputs`. Since `export_ready` is already present in starting_stock, it may satisfy dependencies. Proceed with `install_preview` and submit once confirmed.

## Retrieved Lessons
- **Prerequisite Checks**: Ensure `export_ready` (already available) meets dependencies for `preview_ready` to avoid voiding the image.
- **Single-Use Constraint**: Avoid redundant installations; `preview_ready` is not listed in starting_stock, so it is missing.
- **Work Unit Management**: With 11 work units available, installation and submission will not exceed resource limits.

## Execution Checklist
1. **Inspect Available Outputs**: Confirm `preview_ready` is not in `available_outputs` (initial observation shows it is missing).  
   - Use `inspect` to verify `available_outputs` and remaining resources.  
2. **Install Preview**: Execute `install_preview` to produce `preview_ready`.  
3. **Submit Installation**: Call `submit_installation` once `preview_ready` is confirmed in `available_outputs`.  

## Cautions
- **Prerequisite Risks**: If `preview_ready` requires additional components (e.g., `print_ready`), this skill may fail. Verify dependencies explicitly if uncertainty persists.  
- **No Redundant Steps**: Do not install unrelated components like `raster` or `layout` unless required.  
- **Work Unit Limits**: 11 work units are available for installation; submission costs zero units.  

Current observations and environment feedback always override this skill.