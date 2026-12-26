# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in sequence to achieve the required outputs, ensuring dependencies are met and resources are used efficiently.

## Possible Strategies
1. **Inspect Current State**: Verify that `export_ready` and `print_ready` are not already available.
2. **Install Export**: Use `install_export` to make `export_ready` available.
3. **Install Print**: Use `install_print` after confirming all prerequisites (runtime, font, glyph, text, raster) are already installed.
4. **Submit**: Finalize the work order once both `export_ready` and `print_ready` are confirmed.

## Retrieved Lessons
- **Dependency Validation**: Ensure all prerequisites for `install_print` (runtime, font, glyph, text, raster) are already installed from the starting stock.
- **Prerequisite Checks**: Install components only after their dependencies are met to avoid voiding the image.

## Execution Checklist
1. **Inspect**: Use `inspect` to confirm `export_ready` and `print_ready` are not already available.
2. **Install Export**: Execute `install_export` to produce `export_ready`.
3. **Install Print**: Execute `install_print` to produce `print_ready` (prerequisites already met).
4. **Submit**: Use `submit_installation` when both `export_ready` and `print_ready` are in `available_outputs`.

## Cautions
- Avoid reinstalling already-ready components to prevent image voiding.
- Use work units efficiently to minimize calls.
- Ensure no missing prerequisites are present before installing `install_print`.