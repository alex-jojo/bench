# Install Print for Target Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the target output `print_ready`, ensuring no unnecessary installations and proper submission.

## Possible Strategies
1. **Inspect the current state** to confirm `print_ready` is missing.
2. **Install the Print component** using `install_print` if it is not already ready.
3. **Submit the installation** once `print_ready` is confirmed as ready.

## Retrieved Lessons
- **sequential-component-dependency-chain**: Follow ordered installation logic, but in this case, only `print_ready` is needed.
- **dependency-cu05-cu05-r07**: Verify that no prerequisites are missing for `print_ready` (none are required in this task).

## Execution Checklist
1. **Inspect** the current image to confirm `print_ready` is not already available in `available_outputs`.
2. **Install Print** using `install_print` (produces `print_ready`).
3. **Submit** the installation via `submit_installation` once `print_ready` is confirmed in `available_outputs`.

## Cautions
- **Do not install** `print_ready` if it is already ready (voids the image).
- **Ensure** no other components are installed unless required by hidden dependencies (none are needed here).
- **Submit only** when all requested outputs (`print_ready`) are confirmed ready.
- **Work units** are limited, so avoid unnecessary steps.