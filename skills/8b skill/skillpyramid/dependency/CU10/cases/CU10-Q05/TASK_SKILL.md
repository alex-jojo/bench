# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with font, glyph, and runtime already available, ensuring both outputs are ready for use.

## Possible Strategies
1. Validate prerequisites for Preview and Print using `inspect` to avoid installation failures.
2. Install required components in parallel if prerequisites are met, then submit.

## Retrieved Lessons
- **Prerequisite Validation**: Always check `available_outputs` before installing components (dependency-cu10-cu10-r18).
- **Dependency Order**: Print requires runtime, glyph, font, text, and raster (dependency-cu10-cu10-r13).
- **Sequential Installation**: Preview requires runtime, glyph, font, layout, and screen (dependency-cu10-cu10-r11).

## Execution Checklist
1. **Inspect Initial State**: Confirm `font_ready`, `glyph_ready`, and `runtime_ready` are present via `inspect`.
2. **Install Missing Prerequisites**:
   - If `text_ready` or `raster_ready` are missing, install them to satisfy Print dependencies.
   - If `layout_ready` or `screen_ready` are missing, install them to satisfy Preview dependencies.
3. **Install Preview**: Use `install_preview` to produce `preview_ready` only if prerequisites are met.
4. **Install Print**: Use `install_print` to produce `print_ready` only if prerequisites are met.
5. **Submit Installation**: Call `submit_installation` when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Resource Limits**: Ensure work units (starting at 11) are sufficient for all installations.
- **Prerequisite Failures**: Installing without required components (e.g., missing `text_ready`) voids the image.
- **Order Sensitivity**: Reorder installations if dependencies are confirmed or work units permit.
- **Submission Only When Ready**: Submit only when both `preview_ready` and `print_ready` are explicitly available.

Current observations and environment feedback always override this skill.