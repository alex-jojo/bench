# Install Export and Print for Required Outputs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in sequence to achieve the required outputs `export_ready` and `print_ready`, following dependency rules and resource constraints.

## Possible Strategies
1. **Verify Initial State**: Confirm no components are already ready (as per starting_stock).
2. **Install Export**: Use `install_export` to produce `export_ready`.
3. **Install Print**: Use `install_print` to produce `print_ready`.
4. **Submit**: Use `submit_installation` when both outputs are confirmed.

## Retrieved Lessons
- **Ordered Installation**: Follow the sequence of installing components to avoid dependency violations.
- **Resource Management**: Monitor work units and release candidates to prevent premature image voiding.

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to confirm `available_outputs` contains no ready components.
2. **Install Export**: Execute `install_export` to produce `export_ready`.
3. **Verify Export Readiness**: Ensure `export_ready` is in `available_outputs` before proceeding.
4. **Install Print**: Execute `install_print` to produce `print_ready`.
5. **Verify Print Readiness**: Confirm `print_ready` is in `available_outputs`.
6. **Submit Installation**: Use `submit_installation` only when both `export_ready` and `print_ready` are explicitly installed.

## Cautions
- **Avoid Reinstallation**: Do not reinstall components already in `available_outputs` (e.g., `export_ready` or `print_ready`).
- **Work Unit Constraints**: Install only components that require work units (e.g., `install_export` and `install_print`).
- **Dependency Chain**: If `print_ready` depends on other components (e.g., `runtime`, `font`), ensure they are installed first. However, this task only requires `print_ready`, so install it directly if no dependencies are explicitly stated.
- **Submission Validation**: Submit only when both required outputs are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.