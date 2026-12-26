# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in sequence to achieve the required outputs, ensuring all prerequisites are met before finalization.

## Possible Strategies
1. **Inspect Current State**: Verify that Export and Print are not already ready using the `inspect` tool.
2. **Install Export**: Use `install_export` to install the Export component if it is not already ready.
3. **Install Print**: Use `install_print` to install the Print component after Export is installed.
4. **Submit Workstation**: Once both components are ready, submit the workstation using `submit_installation`.

## Retrieved Lessons
- **Sequential Installation**: Install components in the correct order to avoid voiding the image (sequential-component-installation-for-required-output).
- **Single-Use Installation**: Ensure components are installed only once and avoid reinstalling already ready components (sequential-component-installation-pattern).
- **Dependency Management**: Follow the sequence of installations as defined by the task’s dependencies (dependency-cu04-cu04-r11).

## Execution Checklist
1. **Inspect Workstation**: Use `inspect` to confirm `export_ready` and `print_ready` are not in `available_outputs`.
2. **Install Export**: If `export_ready` is not ready, execute `install_export` to produce `export_ready`.
3. **Install Print**: After `export_ready` is confirmed, execute `install_print` to produce `print_ready`.
4. **Submit**: Once both `export_ready` and `print_ready` are in `available_outputs`, execute `submit_installation`.

## Cautions
- **Prerequisite Check**: Ensure no prerequisites are missing before installing a component. Installing a ready component voids the image.
- **Work Unit Efficiency**: Use work units efficiently, as each installation consumes one unit.
- **Independent Installations**: Components like Export and Print can be installed in any order as they are independent.
- **Submission Timing**: Submit only when both required outputs are ready to avoid voiding the image.

Current observations and environment feedback always override this skill.