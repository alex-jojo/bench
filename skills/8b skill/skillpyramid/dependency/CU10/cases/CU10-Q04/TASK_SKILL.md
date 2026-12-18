# Install Print Ready Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to produce `print_ready` and submit the work order when the required output is complete.

## Possible Strategies
1. Verify `print_ready` is not already available in `available_outputs`.
2. Install the Print component using `install_print` to produce `print_ready`.
3. Submit the installation once `print_ready` is confirmed.

## Retrieved Lessons
- **Prerequisite Check**: `print_ready` requires `runtime_ready` (already present in starting_stock).
- **Single-Use Constraint**: Installing components with missing prerequisites voids the image.
- **Submission Rule**: Submit only when `print_ready` is explicitly produced.

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm `print_ready` is not already in `available_outputs`.
2. **Install Print Component**: If `print_ready` is missing, call `install_print` to produce it. This consumes 1 work unit.
3. **Submit Installation**: Once `print_ready` is confirmed in `available_outputs`, call `submit_installation` to finalize the work order.

## Cautions
- **Work Unit Limit**: Only 11 work units are available; ensure installation steps do not exceed this.
- **Prerequisite Validity**: `runtime_ready` is already present in starting_stock, so no additional steps are needed.
- **Submission Validity**: Submit only when `print_ready` is explicitly produced to avoid voiding the image.