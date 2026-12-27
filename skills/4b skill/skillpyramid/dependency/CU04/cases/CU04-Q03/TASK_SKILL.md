# Print Ready Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component if not already available, ensuring the workstation meets the required output of `print_ready`.

## Possible Strategies
1. **Check Availability**: Use `inspect` to verify if `print_ready` is already available.
2. **Install Dependencies**: If `print_ready` is not available, install required components in sequence (font, text, layout, pdf, raster) to satisfy dependencies.
3. **Install Print**: Once dependencies are met, install the `print_ready` component.
4. **Submit**: Confirm all required outputs are ready and submit the workstation.

## Retrieved Lessons
- **Sequential Installation**: Install components in order (font, text, layout, pdf, raster, print) to ensure dependencies are met.
- **Single-Use Rule**: Avoid installing components already ready or with missing prerequisites.
- **Dependency Chain**: The Print component may depend on other components (font, text, layout, pdf, raster).

## Execution Checklist
1. **Inspect**: Use `inspect` to check available outputs. Starting stock includes `glyph_ready` and `runtime_ready`.
2. **Check Print Status**: If `print_ready` is not in `available_outputs`, proceed to install dependencies.
3. **Install Font**: If `font_ready` is not available, install it using `install_font`.
4. **Install Text**: If `text_ready` is not available, install it using `install_text`.
5. **Install Layout**: If `layout_ready` is not available, install it using `install_layout`.
6. **Install PDF**: If `pdf_ready` is not available, install it using `install_pdf`.
7. **Install Raster**: If `raster_ready` is not available, install it using `install_raster`.
8. **Install Print**: Install `print_ready` using `install_print`.
9. **Submit**: Use `submit_installation` to confirm all required outputs are ready.

## Cautions
- **Dependency Check**: Ensure all prerequisites for `print_ready` are installed. Missing dependencies void the image.
- **Single-Use Installations**: Do not reinstall components already ready (e.g., `glyph_ready`, `runtime_ready`).
- **Unlisted Prerequisites**: If `print_ready` fails, it may depend on unlisted components (e.g., `layout_config_ready`). Further investigation may be needed.
- **Work Units**: Monitor work units to avoid exhaustion during installation steps.

Current observations and environment feedback always override this skill.