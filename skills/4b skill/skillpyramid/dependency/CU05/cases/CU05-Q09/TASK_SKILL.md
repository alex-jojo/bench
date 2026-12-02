# Install Preview and Print for Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to achieve the required outputs, leveraging existing ready components and managing work units efficiently.

## Possible Strategies
1. **Inspect Current State**: Verify if Preview and Print are already ready using `inspect`.
2. **Install Missing Components**: Install Preview and Print in sequence if they are not already ready.
3. **Submit Installation**: Finalize the work order once all required outputs are confirmed.

## Retrieved Lessons
- **Sequential Installation**: Follow dependency chains to ensure no prerequisites are missing (sequential-component-installation-with-dependency-chains).
- **Resource Management**: Track work units and avoid unnecessary installations (dependency-cu05-cu05-r19).

## Execution Checklist
1. **Inspect**: Use `inspect` to confirm `preview_ready` and `print_ready` are not already available in `available_outputs`.
2. **Install Preview**: Execute `install_preview` to produce `preview_ready` if not already present.
3. **Install Print**: Execute `install_print` to produce `print_ready` if not already present.
4. **Submit**: Use `submit_installation` only when `export_ready`, `preview_ready`, and `print_ready` are all confirmed in `available_outputs`.

## Cautions
- **Avoid Redundancy**: Do not install components already ready, as it voids the image.
- **Work Unit Management**: Ensure sufficient work units remain after installations.
- **Dependency Checks**: Verify prerequisites for each installation, though Preview and Print may not require additional dependencies.
- **Single-Use Rule**: Installing a component with missing prerequisites voids the image and ends the order.

Current observations and environment feedback always override this skill.