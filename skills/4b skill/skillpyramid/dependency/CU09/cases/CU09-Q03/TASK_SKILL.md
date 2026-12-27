# Install Print for Ready

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required output `print_ready` when it is the only missing output.

## Possible Strategies
1. Confirm that `print_ready` is not already available in the current image.
2. Install the `Print` component using the `install_print` tool.
3. Submit the work order once `print_ready` is confirmed.

## Retrieved Lessons
- **sequential-component-installation**: Apply for single-component installation when no dependencies are involved.
- **dependency-cu09-cu09-r16**: Verify the starting_stock state to ensure no redundant installations are attempted.

## Execution Checklist
1. **Inspect** the current available outputs to confirm `print_ready` is missing.
2. **Install** the `Print` component using `install_print`.
3. **Submit** the work order once `print_ready` is confirmed in available_outputs.

## Cautions
- Avoid installing components already present in the starting_stock (e.g., `glyph_ready`, `runtime_ready`).
- Use work_units efficiently, as each installation consumes one unit.
- Do not attempt to install components with missing prerequisites, as this voids the image.

Current observations and environment feedback always override this skill.