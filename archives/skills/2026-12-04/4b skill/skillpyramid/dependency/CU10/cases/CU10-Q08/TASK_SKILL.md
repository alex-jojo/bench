# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components on a workstation to achieve the required outputs `export_ready` and `print_ready`, adhering to dependency rules and resource constraints.

## Possible Strategies
1. **Inspect the current state** to confirm which components are already ready.
2. **Install Export** first, as it is a required output and may depend on other components.
3. **Install Print** after ensuring all prerequisites are met, based on observed dependency chains.
4. **Submit** when both `export_ready` and `print_ready` are confirmed in `available_outputs`.

## Retrieved Lessons
- **Sequential installation**: Follow the order of component dependencies (e.g., install Export after all other components, as observed in `dependency-cu10-cu10-r01`).
- **Resource tracking**: Monitor work units and call limits to avoid irreversible failures.
- **Prerequisite checks**: Ensure no missing prerequisites for `print_ready` (e.g., `runtime_ready` or other components).

## Execution Checklist
1. **Inspect** the current state to verify `export_ready` and `print_ready` are not already available.
2. **Install Export** using `install_export` if not already ready.
3. **Install Print** using `install_print` if not already ready, ensuring all prerequisites (e.g., `runtime_ready`) are met.
4. **Submit** using `submit_installation` only when both `export_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- Avoid installing components already in `starting_stock` (e.g., `font_ready`, `glyph_ready`).
- Ensure sufficient work units remain for required installations.
- If `print_ready` fails due to missing prerequisites, void the image and end the order.
- Submit only when all requested outputs are explicitly ready in `available_outputs`.

Current observations and environment feedback always override this skill.