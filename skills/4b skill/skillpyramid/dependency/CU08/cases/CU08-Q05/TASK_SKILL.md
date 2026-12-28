# Install Preview and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to achieve the required outputs `preview_ready` and `print_ready` when they are not already available in the starting stock.

## Possible Strategies
Install the Preview and Print components directly since they are not in the starting stock and no dependencies are required for this task. Use the `install_preview` and `install_print` tools to fulfill the required outputs.

## Retrieved Lessons
- **install_single_component**: Install each component individually without unnecessary dependencies.
- **dependency-based-installation-sequence**: Ensure no unnecessary dependencies are installed, as the task only requires `preview_ready` and `print_ready`.

## Execution Checklist
1. **Inspect current available outputs** to confirm `preview_ready` and `print_ready` are not already available.
2. **Install Preview component** using `install_preview` if not already ready.
3. **Install Print component** using `install_print` if not already ready.
4. **Submit the work order** using `submit_installation` only when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- Avoid installing components already in the starting stock (e.g., `font_ready`, `glyph_ready`, `runtime_ready`).
- Use `inspect` to verify states before installation.
- Submit only when both required outputs are ready to prevent image voiding.
- Ensure no missing prerequisites are present for `preview_ready` or `print_ready` (e.g., check if `layout_ready` or other components are required).