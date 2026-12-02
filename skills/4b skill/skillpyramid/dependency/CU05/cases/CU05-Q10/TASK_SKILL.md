# Preview Ready Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component when not already ready and submit the workstation to achieve `preview_ready`.

## Possible Strategies
1. **Check Current State**: Use `inspect` to confirm `preview_ready` is not already available.  
2. **Install Preview**: Execute `install_preview` if the component is not ready.  
3. **Submit**: Use `submit_installation` only after `preview_ready` is confirmed.  

## Retrieved Lessons
- **Sequential Installation**: Follow dependency chains (e.g., ensure prerequisites like `runtime_ready` are present).  
- **Resource Management**: Monitor work units and avoid unnecessary installations to preserve resources.  

## Execution Checklist
1. **Inspect State**:  
   - Use `inspect` to verify `preview_ready` is not in `available_outputs`.  
   - Confirm no prerequisites are missing (e.g., `runtime_ready` is already installed).  

2. **Install Preview**:  
   - Execute `install_preview` if `preview_ready` is not yet available.  
   - Ensure no prerequisites are missing to avoid voiding the image.  

3. **Submit Workstation**:  
   - Use `submit_installation` only after `preview_ready` is confirmed in `available_outputs`.  
   - Validate all required outputs (only `preview_ready`) are explicitly ready.  

## Cautions
- **Prerequisite Check**: Installing `install_preview` requires `runtime_ready` (already present in starting stock).  
- **Single-Use Rule**: Do not install `preview_ready` if it is already ready; this voids the image.  
- **Resource Constraints**: Use work units efficiently; submission is valid even with remaining units as long as `preview_ready` is ready.  
- **No Redundancy**: Only install `install_preview` if not already present.  

Current observations and environment feedback always override this skill.