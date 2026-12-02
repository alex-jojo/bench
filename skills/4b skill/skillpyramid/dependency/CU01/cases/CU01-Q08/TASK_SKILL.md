# Install Export and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components on a workstation to meet the required output criteria, ensuring efficient use of resources and adherence to installation rules.

## Possible Strategies
1. **Inspect Current State**: Verify which components are already ready using the `inspect` tool.
2. **Install Missing Components**: Directly install `install_export` and `install_print` if they are not already ready.
3. **Submit Upon Completion**: Once both `export_ready` and `print_ready` are confirmed, submit the work order.

## Retrieved Lessons
- **Direct Installation**: Install required components directly without unnecessary prerequisites (e.g., `export_ready` and `print_ready` do not depend on other components).
- **Avoid Redundancy**: Do not reinstall components already present in the starting stock.
- **Resource Management**: Ensure sufficient work units are available for installations (11 units available in this case).

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm the current state of `export_ready` and `print_ready`.
2. **Install Export Component**: If `export_ready` is not present, execute `install_export`.
3. **Install Print Component**: If `print_ready` is not present, execute `install_print`.
4. **Submit Installation**: Once both `export_ready` and `print_ready` are confirmed, use `submit_installation`.

## Cautions
- **No Redundant Installations**: Do not install components already present in the starting stock (e.g., `font_ready`, `glyph_ready`, etc.).
- **Prerequisite Check**: Ensure no missing prerequisites exist for `install_export` or `install_print`. If prerequisites are missing, installation will void the image.
- **Work Unit Limit**: Install only if work units are available (11 units in this case).
- **Single-Use Installation**: Installing a component already ready or with missing prerequisites voids the image and ends the order.

Current observations and environment feedback always override this skill.