# Preview Installation Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Installs the Preview component (`preview_ready`) on the workstation after validating all prerequisites, ensuring the required output is achieved without voiding the image.

## Possible Strategies
1. **Prerequisite Validation**: Use `inspect` to confirm `preview_ready` is missing and verify all dependencies (e.g., `layout_ready`, `raster_ready`, or other unobserved components) are present.
2. **Sequential Installation**: Install `preview_ready` using `install_preview` only after dependencies are validated.
3. **Submission**: Submit the workstation once `preview_ready` is confirmed in `available_outputs`.

## Retrieved Lessons
- **Prerequisite Validation**: Relies on the `prerequisite-validation-installation` framework to ensure dependencies are met before installation.
- **Dependency Checks**: Uses logic from `dependency-cu06-cu06-r08` to confirm prerequisites for `preview_ready` are satisfied.
- **Work Unit Management**: Tracks remaining work units to ensure installation steps are feasible.

## Execution Checklist
- **Step 1**: Inspect `available_outputs` to confirm `preview_ready` is missing and check for missing prerequisites (e.g., `layout_ready`, `raster_ready`).  
  - Use `inspect` to read `available_outputs` and `episode_completed_operations`.  
  - Verify `layout_ready` is present (from `starting_stock`).  
  - Confirm no other prerequisites (e.g., `raster_ready`) are missing.  

- **Step 2**: Install `preview_ready` using `install_preview` if all prerequisites are met.  
  - Consumes 1 work unit (remaining: 11 → 10).  
  - Ensure no missing prerequisites to avoid voiding the image.  

- **Step 3**: Submit the installation using `submit_installation` when `preview_ready` is confirmed in `available_outputs`.  
  - Validate `preview_ready` is present before submission.  

## Cautions
- **Missing Prerequisites**: Installing `preview_ready` without validated dependencies (e.g., missing `raster_ready`) voids the image.  
- **Work Unit Limits**: Ensure sufficient work units (≥1) for installation.  
- **Dependency Conflicts**: Reorder installations only if dependencies remain satisfied.  
- **Submission Timing**: Submit only when `preview_ready` is confirmed and no prerequisites are missing.  

Current observations and environment feedback always override this skill.