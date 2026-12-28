# Install Preview and Print for Workstation Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to achieve the required outputs for workstation delivery, ensuring all prerequisites are met and no unnecessary installations occur.

## Possible Strategies
1. **Inspect Current State**: Verify which components are already installed (font_ready, glyph_ready, runtime_ready) and which are missing (preview_ready, print_ready).
2. **Install Missing Components**: Use the `install_preview` and `install_print` tools to install the required components, ensuring no prerequisites are missing.
3. **Submit Upon Completion**: Once both `preview_ready` and `print_ready` are confirmed, submit the work order.

## Retrieved Lessons
- **Use Direct Installation**: Install `install_preview` and `install_print` directly as they are the only required outputs.
- **Avoid Unnecessary Installations**: Do not install components like `install_pdf` or `install_layout` unless they are prerequisites for the required outputs.
- **Prerequisite Validation**: Ensure that `runtime_ready` (already present) is a prerequisite for `install_preview` and `install_print`.

## Execution Checklist
1. **Inspect Available Outputs**: Confirm that `font_ready`, `glyph_ready`, and `runtime_ready` are present.
2. **Install Preview**: Execute `install_preview` to produce `preview_ready`.
3. **Install Print**: Execute `install_print` to produce `print_ready`.
4. **Submit**: Once both `preview_ready` and `print_ready` are in `available_outputs`, submit the work order using `submit_installation`.

## Cautions
- **Do Not Install Non-Required Components**: Avoid installing components like `install_pdf` or `install_layout` unless they are explicitly required.
- **Check Prerequisites**: Ensure that `runtime_ready` is a prerequisite for `install_preview` and `install_print`. If missing, the installation will void the image.
- **Submit Only When Ready**: Submit the work order only after both required outputs are confirmed to avoid irreversible failures.

Current observations and environment feedback always override this skill.