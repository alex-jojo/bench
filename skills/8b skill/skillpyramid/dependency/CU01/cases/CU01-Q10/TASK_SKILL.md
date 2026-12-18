# Install Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component (`preview_ready`) and submit the workstation when all required outputs are fulfilled.

## Possible Strategies
1. **Verify Prerequisites**: Confirm `preview_ready` is not already available in `available_outputs`.  
2. **Install Preview**: Use `install_preview` to produce `preview_ready`.  
3. **Submit**: Finalize the installation via `submit_installation` once `preview_ready` is confirmed.

## Retrieved Lessons
- **Dependency Validation (dependency-cu01-cu01-r06)**: Installing `preview_ready` requires unlisted prerequisites (e.g., `layout_ready` or others). Verify `available_outputs` before installation.  
- **Sequential Installation (dependency-cu01-cu01-r08)**: Avoid redundant steps. Only install `preview_ready` if not already present.  

## Execution Checklist
- **Check Availability**: Use `inspect` to confirm `preview_ready` is not in `available_outputs`.  
- **Install Preview**: Execute `install_preview` if `preview_ready` is missing.  
- **Submit**: Call `submit_installation` only when `preview_ready` is confirmed in `available_outputs`.  

## Cautions
- **Prerequisite Risks**: Ensure no hidden dependencies (e.g., `layout_ready`, `raster_ready`) are missing, as their absence may void the image.  
- **Resource Limits**: Installing `preview_ready` consumes 1 work unit and 1 call. Ensure sufficient resources before proceeding.  
- **Single-Use Constraint**: Installing a duplicate component or missing prerequisites permanently voids the image.  

Current observations and environment feedback always override this skill.