# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the required outputs (export_ready, preview_ready, print_ready) when Export is already ready.

## Possible Strategies
1. Confirm Export is already ready (as per starting_stock).
2. Install Preview and Print components in any order, as they are independent.
3. Submit the workstation once all required outputs are ready.

## Retrieved Lessons
- **Component Installation with Dependency Chains**: Install missing components in sequence, ensuring no prerequisites are missing.
- **Provisional Skill (dependency-cu02-cu02-r01)**: Install components in a validated order to achieve the target output.

## Execution Checklist
1. **Inspect** the current available_outputs to confirm `preview_ready` and `print_ready` are not already present.
2. **Install Preview** using `install_preview` if `preview_ready` is not in available_outputs.
3. **Install Print** using `install_print` if `print_ready` is not in available_outputs.
4. **Submit** the workstation using `submit_installation` when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed as ready.

## Cautions
- Avoid reinstalling components that are already ready (e.g., `export_ready`).
- Ensure sufficient work units are available for installations.
- Follow the single-use installation rule: do not install components with missing prerequisites.
- Submit only when all required outputs are confirmed as ready.