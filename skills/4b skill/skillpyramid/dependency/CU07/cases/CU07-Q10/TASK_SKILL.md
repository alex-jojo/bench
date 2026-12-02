# Install Preview for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to meet the required output of "preview_ready" when it is not already available in the workstation.

## Possible Strategies
1. **Inspect the current state** to confirm whether "preview_ready" is already available.
2. **Install the Preview component** using the `install_preview` tool if it is not already present.
3. **Submit the workstation** once "preview_ready" is confirmed as the final output.

## Retrieved Lessons
- **dependency-cu07-cu07-r12**: Preview installation requires "layout_ready" to be present, which is already available in the starting stock.
- **dependency-cu07-cu07-r04**: Check starting stock for pre-installed components to avoid redundant installations.

## Execution Checklist
1. **Inspect** the available_outputs to confirm "preview_ready" is not already present.
2. **Install Preview** using `install_preview` if "preview_ready" is not in the available_outputs.
3. **Submit** the workstation via `submit_installation` once "preview_ready" is confirmed as the final output.

## Cautions
- Do not install components already present in the starting_stock (e.g., "layout_ready" is already available).
- Ensure no prerequisites are missing for Preview installation (e.g., "layout_ready" must be present).
- If "preview_ready" is already available, skip installation and submit immediately.

Current observations and environment feedback always override this skill.