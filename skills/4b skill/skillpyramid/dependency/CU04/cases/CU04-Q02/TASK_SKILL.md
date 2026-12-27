# Install Export for Target Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the target output `export_ready` when no additional dependencies are required, leveraging existing pre-installed components.

## Possible Strategies
Install the `install_export` tool directly, as `export_ready` is the only required output and no dependency chain is specified in the task. Verify the installation via inspection before submission.

## Retrieved Lessons
- **sequential-component-installation-pattern**: Direct installation of the target component when no dependencies are implied.
- **sequential-component-installation**: Submit only after confirming the required output is ready.

## Execution Checklist
1. **Install Export Component**: Use `install_export` to install the Export component. This is necessary as `export_ready` is not present in the starting stock.
2. **Verify Readiness**: Inspect the workstation to confirm `export_ready` is now available in `available_outputs`.
3. **Submit Installation**: Once `export_ready` is confirmed, use `submit_installation` to finalize the work order.

## Cautions
- Ensure no prerequisites are missing for `install_export` (none are required in this task).
- Installing a component already ready or with missing prerequisites voids the image, so verify readiness before installation.
- Submit only when all requested outputs (`export_ready`) are confirmed as ready.

Current observations and environment feedback always override this skill.