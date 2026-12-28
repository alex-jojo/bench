# Install Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to fulfill the target output of `print_ready` when it is not already available in the starting stock.

## Possible Strategies
1. Use the `inspect` tool to verify the current state of `available_outputs`.
2. If `print_ready` is not present, install it using the `install_print` tool.
3. Submit the work order once `print_ready` is confirmed as ready.

## Retrieved Lessons
- **component-installation-with-dependency-chains**: Direct installation of `print_ready` is valid when no dependencies are specified in the task context.
- **dependency-cu02-cu02-r13**: The `install_print` tool directly produces `print_ready`, which is the required output. Other components (e.g., `runtime_ready`, `glyph_ready`) are not prerequisites for `print_ready`.

## Execution Checklist
1. **Inspect the current state** of the workstation using `inspect` to confirm `print_ready` is not already available.
2. **Install the Print component** via `install_print` if `print_ready` is not present in `available_outputs`.
3. **Submit the work order** using `submit_installation` once `print_ready` is confirmed as ready.

## Cautions
- Ensure no prerequisites are missing before installing `print_ready` to avoid voiding the image.
- Do not install `print_ready` if it is already available, as this would violate the single-use installation rule.
- Submit only when `print_ready` is explicitly confirmed as ready in `available_outputs`.

Current observations and environment feedback always override this skill.