# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components on a workstation to achieve the required outputs `export_ready` and `print_ready` with minimal calls, leveraging existing resources and starting stock.

## Possible Strategies
1. **Install Export**: Use `install_export` to activate the Export component if not already ready.
2. **Install Print**: Use `install_print` to activate the Print component if not already ready.
3. **Submit**: Confirm both outputs are ready and submit the workstation using `submit_installation`.

## Retrieved Lessons
- **Sequential Installation**: Follow the order of `install_export` followed by `install_print` to ensure no dependencies are missed (adapted from `sequential-component-dependency-chain`).
- **Resource Efficiency**: Use available work units (11) to install two components, ensuring no overage.

## Execution Checklist
1. **Inspect Available Outputs**: Confirm `export_ready` and `print_ready` are not already in `available_outputs`.
2. **Install Export**:
   - Use `install_export` if `export_ready` is not present.
   - Verify `export_ready` is added to `available_outputs`.
3. **Install Print**:
   - Use `install_print` if `print_ready` is not present.
   - Verify `print_ready` is added to `available_outputs`.
4. **Submit Installation**:
   - Only submit when both `export_ready` and `print_ready` are confirmed in `available_outputs`.
   - Use `submit_installation` to finalize the task.

## Cautions
- **Avoid Redundant Installations**: Do not install components already in `available_outputs` (e.g., `font_ready`, `glyph_ready`).
- **Resource Management**: Ensure work units (11) are sufficient for two installations. Installing a component with missing prerequisites voids the image.
- **Order Sensitivity**: While `export_ready` and `print_ready` are independent, follow the sequence to align with the framework’s subgoals and avoid voiding the image.
- **Environment Feedback**: Current observations and resource counts override this skill; adapt if unexpected states arise (e.g., insufficient work units).

Current observations and environment feedback always override this skill.