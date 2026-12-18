# Install Preview and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the target requirement of having both `preview_ready` and `print_ready` outputs available.

## Possible Strategies
Install the required components in sequence, leveraging existing foundational components from the starting stock. Verify prerequisites are met before proceeding.

## Retrieved Lessons
- **install-runtime-glyph**: Ensures runtime and glyph components are installed as foundational prerequisites.
- **dependency-cu04-cu04-r11**: Highlights the need for screen_ready as a prerequisite for preview_ready, though not explicitly required by the task.
- **dependency-cu04-cu04-r14**: Indicates potential dependencies for print_ready (e.g., raster_ready), but the task does not specify these.

## Execution Checklist
- **Verify Prerequisites**: Confirm `font_ready`, `glyph_ready`, and `runtime_ready` are available (already in starting_stock).
- **Install Preview**: Use `install_preview` to produce `preview_ready`. Note: This may require `screen_ready` as a prerequisite, which is not in starting_stock.
- **Install Print**: Use `install_print` to produce `print_ready`. Note: This may require additional components like `raster_ready`, which are not in starting_stock.
- **Submit Installation**: Use `submit_installation` once both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Missing Prerequisites**: Installing `preview_ready` or `print_ready` without required components (e.g., `screen_ready`, `raster_ready`) will void the image.
- **Resource Constraints**: Ensure sufficient work units (11 available) and remaining calls (13) for installation steps.
- **Order Sensitivity**: Installing components out of order or reinstalling already-ready components will end the order.

Current observations and environment feedback always override this skill.