# Install Export and Submit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to produce `export_ready` and submit the workstation when all required outputs are fulfilled.

## Possible Strategies
1. Verify `export_ready` is not already available in `available_outputs`.
2. Install the `export` component using `install_export` to generate `export_ready`.
3. Submit the installation once `export_ready` is confirmed.

## Retrieved Lessons
- **Prerequisite Validation**: Ensure no missing prerequisites for `export` installation (no dependencies listed in starting_stock).
- **Independent Installation**: Components like `font_ready` can be installed standalone, implying `export_ready` may not require additional steps.
- **Submission Condition**: Submit only when `export_ready` is present and no prerequisites are missing.

## Execution Checklist
1. **Inspect Available Outputs**:  
   Use `inspect` to confirm `export_ready` is not already in `available_outputs`.  
   *If `export_ready` is present, submission can proceed immediately.*

2. **Install Export Component**:  
   Execute `install_export` to produce `export_ready`.  
   *Consumes 1 work unit (remaining_work_units ≥ 1 required).*

3. **Submit Installation**:  
   Call `submit_installation` once `export_ready` is confirmed in `available_outputs`.  
   *Valid only if `export_ready` is present and no prerequisites are missing.*

## Cautions
- **Prerequisite Risks**: If `export` depends on unlisted components (e.g., `layout` or `raster`), installation may void the image.  
- **Work Unit Limits**: Ensure sufficient work units (≥1) before installing `export`.  
- **Submission Timing**: Submit only after `export_ready` is explicitly produced; premature submission fails.  

Current observations and environment feedback always override this skill.