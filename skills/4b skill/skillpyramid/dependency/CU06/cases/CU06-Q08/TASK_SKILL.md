# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in a workstation to meet the required outputs, ensuring compliance with single-use installation rules and dependency constraints.

## Possible Strategies
1. **Inspect Current State**: Verify that Export and Print are not already ready using the `inspect` tool.
2. **Install Export**: Use `install_export` to install the Export component if not already ready.
3. **Install Print**: Use `install_print` to install the Print component if not already ready.
4. **Submit**: Confirm both components are ready and submit the workstation using `submit_installation`.

## Retrieved Lessons
- **Ordered Component Installation**: Follow the sequence of installing Export first, then Print, to avoid conflicts or voids.
- **Prerequisite Validation**: Ensure all dependencies for Print are met (e.g., layout_ready from starting stock) before installing Print.

## Execution Checklist
1. **Inspect**: Use `inspect` to confirm `export_ready` and `print_ready` are not already present.
2. **Install Export**: If `export_ready` is not present, execute `install_export`.
3. **Install Print**: If `print_ready` is not present, execute `install_print`. Ensure prerequisites (e.g., layout_ready) are met.
4. **Submit**: Once both `export_ready` and `print_ready` are confirmed in `available_outputs`, use `submit_installation`.

## Cautions
- **Single-Use Rule**: Do not reinstall already-ready components (e.g., if `export_ready` or `print_ready` were pre-installed).
- **Dependency Check**: Verify that Print’s prerequisites (e.g., layout_ready) are satisfied before installation.
- **Work Unit Management**: Use work units efficiently to minimize calls and avoid resource exhaustion.
- **Submission Validation**: Submit only when both required outputs are explicitly ready in `available_outputs`.

Current observations and environment feedback always override this skill.