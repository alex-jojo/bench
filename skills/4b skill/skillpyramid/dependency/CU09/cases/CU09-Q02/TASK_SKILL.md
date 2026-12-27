# Install Export for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the target output of `export_ready` while adhering to prerequisite constraints and resource limits.

## Possible Strategies
1. Confirm `export_ready` is not already present in available_outputs.  
2. Install `install_export` to produce `export_ready`.  
3. Submit the workstation once `export_ready` is confirmed.  

## Retrieved Lessons
- **sequential-component-installation**: Install components in a verified sequence to avoid voiding the image.  
- **dependency-cu09-cu09-r20**: Ensure `text_ready` dependencies are met before attempting new installations.  

## Execution Checklist
1. **Inspect** the current image to verify `export_ready` is not already available.  
2. **Install `install_export`** to produce `export_ready` (no prerequisites required per tool description).  
3. **Submit** the workstation using `submit_installation` when `export_ready` is confirmed in available_outputs.  

## Cautions
- Avoid installing unnecessary components (e.g., `install_raster`) without confirmed prerequisites.  
- Verify resource availability (release_candidates, work_units) before installation.  
- If `install_export` fails (e.g., due to unlisted prerequisites), investigate but do not attempt to install other components without validation.  

Current observations and environment feedback always override this skill.