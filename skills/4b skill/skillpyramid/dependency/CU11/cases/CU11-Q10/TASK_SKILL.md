# Install Preview for Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to fulfill the required output `preview_ready` when it is the only missing component in the workstation.

## Possible Strategies
1. **Inspect Current State**: Verify that `preview_ready` is not already available in `available_outputs`.
2. **Install Preview**: Use the `install_preview` tool to install the component, as it is the only missing required output.
3. **Submit**: Once `preview_ready` is confirmed, submit the workstation to complete the task.

## Retrieved Lessons
- **component-installation-dependency-sequence-management**: Ensure single-use installation constraints are respected by installing only the missing component.
- **dependency-cu11-cu11-r12**: Directly install the Preview component when no implied prerequisites are present in the starting stock.

## Execution Checklist
1. **Inspect** the current state to confirm `preview_ready` is not already available.
2. **Install Preview** using `install_preview` to produce `preview_ready`.
3. **Submit** the workstation via `submit_installation` once `preview_ready` is confirmed in `available_outputs`.

## Cautions
- Avoid installing redundant components not required for `preview_ready`.
- Ensure no prerequisites are missing for Preview (none are implied by the starting stock).
- Submit only when `preview_ready` is confirmed as ready, as premature submission may void the image.