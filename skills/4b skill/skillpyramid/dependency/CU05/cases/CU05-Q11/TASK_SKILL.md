# Install Preview and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components in the correct order to achieve the required outputs, ensuring all dependencies are met and no unnecessary installations are performed.

## Possible Strategies
Install the Preview component first, followed by the Print component, in sequence. Verify that all prerequisites for each installation are already met based on the starting stock and available outputs.

## Retrieved Lessons
- **sequential-component-installation-with-dependency-chains**: Install components in the correct order to avoid voiding the image.
- **dependency-cu05-cu05-r11**: Confirm that the starting stock includes necessary components (e.g., `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, `screen_ready`) to support the installation of Preview and Print.

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm that `preview_ready` and `print_ready` are not already available in `available_outputs`.
2. **Install Preview**: Execute `install_preview` to produce `preview_ready`. Ensure no prerequisites are missing (e.g., `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, `screen_ready` are already installed).
3. **Install Print**: Execute `install_print` to produce `print_ready`. Confirm no prerequisites are missing (e.g., `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, `screen_ready` are already installed).
4. **Submit Installation**: Use `submit_installation` only after both `preview_ready` and `print_ready` are explicitly confirmed in `available_outputs`.

## Cautions
- **Prerequisite Check**: Ensure all components required for Preview and Print are already installed (e.g., `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, `screen_ready`) before attempting installation.
- **No Redundancy**: Do not install unnecessary components unless required by the task.
- **Single-Use Rule**: Installing a component that is already ready or with missing prerequisites voids the image and ends the order. Always verify prerequisites before installation.
- **Submit Only When Ready**: Use `submit_installation` only when both `preview_ready` and `print_ready` are explicitly confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.