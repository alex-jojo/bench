# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the required outputs of export_ready, preview_ready, and print_ready. The workstation is already provisioned with export_ready, so the focus is on ensuring preview_ready and print_ready are achieved.

## Possible Strategies
1. **Inspect Current State**: Verify that preview_ready and print_ready are not already available in the available_outputs.
2. **Install Missing Components**: Use the install_preview and install_print tools to install the required components in sequence.
3. **Submit Upon Completion**: Once both preview_ready and print_ready are confirmed, submit the workstation for final validation.

## Retrieved Lessons
- **Component Installation Dependency-Sequence Management**: Ensure installations follow single-use constraints and avoid redundant steps.
- **Prerequisite Checks**: Confirm that no prerequisites are missing for preview_ready and print_ready (e.g., layout_ready, runtime_ready are already available).
- **Efficient Work Unit Usage**: Install only the necessary components to minimize work unit consumption.

## Execution Checklist
1. **Inspect**: Use `inspect` to confirm that preview_ready and print_ready are not already available.
2. **Install Preview**: Execute `install_preview` to install the Preview component. This will produce `preview_ready`.
3. **Install Print**: Execute `install_print` to install the Print component. This will produce `print_ready`.
4. **Submit**: Use `submit_installation` to finalize the workstation once all required outputs (export_ready, preview_ready, print_ready) are confirmed.

## Cautions
- **Single-Use Installation**: Do not reinstall components that are already ready, as this will void the image.
- **Dependency Validation**: Ensure that no prerequisites for preview_ready or print_ready are missing (e.g., layout_ready, runtime_ready are already installed).
- **Work Unit Management**: Use work units efficiently to avoid exhaustion before completing all required installations.
- **Submission Timing**: Submit only after all required outputs are confirmed ready to avoid invalid submissions.

Current observations and environment feedback always override this skill.