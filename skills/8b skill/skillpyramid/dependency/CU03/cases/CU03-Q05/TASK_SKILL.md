# Preview and Print Installation Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `preview_ready` and `print_ready` components on the workstation, ensuring all prerequisites are validated before installation, and submit the work order when both outputs are ready.

## Possible Strategies
1. **Inspect Initial State**: Verify available outputs and resources to identify missing components.
2. **Install Prerequisites for Preview**: Validate and install any missing components required for `preview_ready` (e.g., `raster_ready`, `screen_ready`).
3. **Install Preview**: Use prerequisite validation to ensure dependencies are met before installing `preview_ready`.
4. **Install Print**: Validate and install `print_ready` using prerequisite checks.
5. **Submit Installation**: Finalize the task once both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Retrieved Lessons
- **Prerequisite Validation**: Use `component-installation-prerequisite-validation` to ensure no missing dependencies before installing `preview_ready` or `print_ready`.
- **Dependency Chain for Preview**: Install `raster_ready` and `screen_ready` if required by `preview_ready` (even if not explicitly listed as outputs).
- **Single-Use Rule**: Avoid installing redundant components to prevent voiding the image.

## Execution Checklist
1. **Inspect**: Use `inspect` to confirm `font_ready`, `glyph_ready`, `runtime_ready` are present and check for missing components.
2. **Install Raster (if missing)**: Execute `install_raster` to produce `raster_ready` if not already available.
3. **Install Screen (if missing)**: Execute `install_screen` to produce `screen_ready` if not already available.
4. **Install Preview**: Use `install_preview` after validating prerequisites via `component-installation-prerequisite-validation`.
5. **Install Print**: Use `install_print` after validating prerequisites via `component-installation-prerequisite-validation`.
6. **Submit**: Call `submit_installation` when both `preview_ready` and `print_ready` are in `available_outputs`.

## Cautions
- **Missing Prerequisites**: Installing `preview_ready` or `print_ready` with missing dependencies voids the image and ends the order.
- **Resource Limits**: Ensure sufficient work units (11 available) for installations; each installation costs 1 work unit.
- **No Redundant Steps**: Avoid installing components not explicitly required for `preview_ready` or `print_ready`.

Current observations and environment feedback always override this skill.