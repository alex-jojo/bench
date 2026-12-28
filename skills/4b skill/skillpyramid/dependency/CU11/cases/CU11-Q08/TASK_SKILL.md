# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to achieve the required outputs for the workstation.

## Possible Strategies
1. **Identify Missing Components**: Confirm that `export_ready` and `print_ready` are not already present in `available_outputs`.
2. **Install Required Components**: Execute `install_export` and `install_print` in sequence, ensuring no prerequisites are missing.
3. **Submit**: Finalize the task by submitting the work image when both outputs are confirmed ready.

## Retrieved Lessons
- **Dependency Management**: Follow the sequence of installations to avoid voiding the image due to missing prerequisites (e.g., `install_runtime` before `install_layout`).
- **Single-Use Installation**: Install components only when unready; reinstallation is prohibited.
- **Work Unit Constraints**: Monitor remaining work units to ensure sufficient resources for installations.

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to verify that `export_ready` and `print_ready` are not already present.
2. **Install Export**: Execute `install_export` to produce `export_ready`.
3. **Install Print**: Execute `install_print` to produce `print_ready`.
4. **Submit**: Use `submit_installation` when both `export_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Prerequisite Check**: Ensure no missing prerequisites exist for `install_export` or `install_print` before installation.
- **Work Unit Management**: Avoid exceeding remaining work units during installations.
- **Submission Timing**: Submit only when both required outputs are confirmed ready to prevent voiding the image.