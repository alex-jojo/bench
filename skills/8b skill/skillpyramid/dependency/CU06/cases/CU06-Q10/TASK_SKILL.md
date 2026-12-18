# Preview Installation Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to meet the required output of preview_ready and submit the completed installation.

## Possible Strategies
Verify that all prerequisites for preview_ready are met, then install the Preview component and submit the work order.

## Retrieved Lessons
- Use the sequential-component-installation skill to ensure dependencies are met, but in this case, since export_ready is already present, direct installation is possible.
- Confirm that the dependency chain up to export_ready is complete before proceeding.

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm `available_outputs` includes `export_ready` (prerequisite for `preview_ready`). 
2. **Install Preview Component**: Execute `install_preview` to produce `preview_ready`. 
3. **Submit Installation**: Call `submit_installation` once `preview_ready` is confirmed in `available_outputs`.

## Cautions
- Installing `preview_ready` without `export_ready` will void the image. 
- Ensure `export_ready` is present before attempting to install `preview_ready`. 
- Submit only after `preview_ready` is successfully installed.