# Print Ready Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required "print_ready" output, ensuring all prerequisites are met and dependencies are validated.

## Possible Strategies
1. **Inspect Current State**: Verify available outputs and resources to identify missing components.
2. **Install Missing Components**: Install required components in validated sequence, ensuring prerequisites are met.
3. **Submit When Ready**: Finalize the work order only after all required outputs are confirmed.

## Retrieved Lessons
- **Dependency Validation**: Install components only after their prerequisites are met (e.g., `font_ready`, `text_ready`, `raster_ready`).
- **Prerequisite Checking**: Ensure all components required for `print_ready` (e.g., `runtime_ready`, `glyph_ready`) are already installed.
- **Single-Use Installations**: Avoid reinstalling already-ready components to prevent image voiding.

## Execution Checklist
1. **Inspect**: Use `inspect` to confirm available outputs (`glyph_ready`, `runtime_ready`) and remaining resources.
2. **Install Font**: Use `install_font` to produce `font_ready` (prerequisite for `print_ready`).
3. **Install Text**: Use `install_text` to produce `text_ready` (prerequisite for `print_ready`).
4. **Install Raster**: Use `install_raster` to produce `raster_ready` (prerequisite for `print_ready`).
5. **Install Print**: Use `install_print` to produce `print_ready` (required output).
6. **Submit**: Use `submit_installation` when all required outputs (`print_ready`) are confirmed in `available_outputs`.

## Cautions
- **Dependency Failures**: Installing `print` without `font_ready`, `text_ready`, or `raster_ready` voids the image.
- **Resource Management**: Track work units (start with 11) and ensure installations do not exceed available resources.
- **Single-Use Rule**: Reinstalling already-ready components (e.g., `glyph_ready`) voids the image.
- **Order Sensitivity**: Follow the validated sequence to avoid irreversible failures; alternative orders are untested.

Current observations and environment feedback always override this skill.