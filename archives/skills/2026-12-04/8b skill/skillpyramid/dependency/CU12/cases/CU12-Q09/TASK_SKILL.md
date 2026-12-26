# Install Export, Preview, and Print Components and Submit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the target workstation requirements and submit the installation when all required outputs are available.

## Possible Strategies
1. **Verify Prerequisites**: Use `inspect` to confirm available outputs and identify missing components.
2. **Install Required Components**: 
   - Install `raster_ready` (prerequisite for `preview_ready`) if not already present.
   - Install `preview_ready` after ensuring prerequisites are met.
   - Install `print_ready` directly as it produces the required output without additional dependencies.
3. **Submit Installation**: Call `submit_installation` only when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are explicitly in `available_outputs`.

## Retrieved Lessons
- **Dependency Management**: From `dependency-cu12-cu12-r12`, `preview_ready` requires `raster_ready` (not in starting stock) and `layout_ready` (already present). Install `raster_ready` first.
- **Direct Installation**: From `dependency-cu12-cu12-r13`, `print_ready` is directly produced by `install_print` with no additional dependencies.
- **Prerequisite Validation**: From `component-installation-dependency-verification`, ensure no missing prerequisites void the image before installation.

## Execution Checklist
1. **Inspect Initial State**:  
   - Use `inspect` to confirm `available_outputs` includes `export_ready` (already present) and identify missing components (`preview_ready`, `print_ready`, `raster_ready`).

2. **Install Raster (if missing)**:  
   - If `raster_ready` is not in `available_outputs`, execute `install_raster` to produce `raster_ready`.  
   - **Check**: Confirm `raster_ready` is added to `available_outputs` after installation.

3. **Install Preview**:  
   - Execute `install_preview` to produce `preview_ready`.  
   - **Check**: Ensure `preview_ready` is in `available_outputs` and no prerequisites are missing.

4. **Install Print**:  
   - Execute `install_print` to produce `print_ready`.  
   - **Check**: Confirm `print_ready` is added to `available_outputs`.

5. **Submit Installation**:  
   - Call `submit_installation` only when `export_ready`, `preview_ready`, and `print_ready` are all in `available_outputs`.  
   - **Check**: Verify submission succeeds with no irreversible failures.

## Cautions
- **Prerequisite Failures**: Installing `preview` without `raster_ready` or `layout_ready` voids the image. Always verify prerequisites before installation.
- **Work Unit Limits**: Each installation consumes 1 work unit (11 available). Avoid redundant installations to conserve resources.
- **Submission Conditions**: Submit only when all required outputs are explicitly available. Premature submission causes failure.
- **Irreversible Actions**: Installing already-ready components or missing prerequisites ends the order permanently.

Current observations and environment feedback always override this skill.