# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to meet the required outputs, leveraging existing pre-installed components and adhering to installation constraints.

## Possible Strategies
1. **Inspect** the current state to confirm missing components.
2. **Install** Export and Print in any valid order (no dependencies specified).
3. **Submit** once both outputs are ready.

## Retrieved Lessons
- **Sequential Installation**: Install components in a valid order to avoid voiding the image (e.g., ensure no missing prerequisites).
- **Component Readiness**: Only install components that are not already ready in the starting stock.

## Execution Checklist
1. **Inspect** the available outputs to confirm `export_ready` and `print_ready` are not already present.
2. **Install Export** if not already ready (`install_export`).
3. **Install Print** if not already ready (`install_print`).
4. **Submit** when both `export_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- Avoid installing components already in the starting stock (e.g., `font_ready`, `glyph_ready`).
- Verify work units are sufficient for the required installations.
- If an installation fails due to missing prerequisites, the image is voided and the task must restart.
- Submit only when both required outputs are explicitly confirmed as ready.

Current observations and environment feedback always override this skill.