# Install Export for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the required output `export_ready`, leveraging existing resources and avoiding unnecessary installations.

## Possible Strategies
1. **Check Starting Stock**: Confirm that `export_ready` is not already present in the initial setup.  
2. **Install Export**: Use the `install_export` tool to install the Export component.  
3. **Submit Workstation**: Once `export_ready` is confirmed, submit the workstation for final verification.

## Retrieved Lessons
- **dependency-cu07-cu07-r01**: `install_export` directly produces `export_ready` and is the sole necessary action.  
- **dependency-cu07-cu07-r04**: Only `font_ready` and other pre-installed components are relevant; `export_ready` does not depend on them.  
- **dependency-cu07-cu07-r06**: Avoid installing components already present (e.g., `font_ready`, `glyph_ready`).  

## Execution Checklist
1. **Inspect Current State**:  
   - Use `inspect` to confirm `export_ready` is not in `available_outputs`.  
   - Verify that `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` are already present.  

2. **Install Export**:  
   - Execute `install_export` to produce `export_ready`.  
   - Ensure sufficient work units (11 available) and release candidates (1) are allocated.  

3. **Submit Workstation**:  
   - Use `submit_installation` only after confirming `export_ready` is in `available_outputs`.  
   - Avoid installing other components (e.g., `install_pdf`, `install_preview`) as they are not required.  

## Cautions
- **Resource Management**: Do not exceed available work units (11) or release candidates (1).  
- **Single-Use Rule**: Installing a component already ready (e.g., `font_ready`) voids the image.  
- **Prerequisite Check**: Ensure no missing dependencies for `install_export` (e.g., `runtime_ready` is already present).  
- **Submission Timing**: Submit only when all required outputs (`export_ready`) are confirmed.  

Current observations and environment feedback always override this skill.