# Install Print for Target Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the target output of `print_ready` when other components are already pre-installed.

## Possible Strategies
Install the `print_ready` component directly, as its prerequisites (font_ready, glyph_ready, layout_ready, pdf_ready, raster_ready, runtime_ready, text_ready) are already present in the starting_stock. No additional installations are required since the required output is supplier-locked and not present in the initial state.

## Retrieved Lessons
- **sequential-component-installation-for-required-output**: Install the Print component directly as it is the required output and its prerequisites are already met.
- **dependency-cu04-cu04-r11**: Confirm that installing `print_ready` is valid when all required prerequisites are already present.

## Execution Checklist
1. **Inspect available_outputs** to confirm that all prerequisites for `print_ready` are already present (font_ready, glyph_ready, layout_ready, pdf_ready, raster_ready, runtime_ready, text_ready).
2. **Install the Print component** using the `install_print` tool, which produces `print_ready`.
3. **Submit the installation** via `submit_installation` once `print_ready` is confirmed in `available_outputs`.

## Cautions
- Ensure no prerequisites are missing before installation. Installing a component that is already ready will void the image.
- Only install the missing component needed for the required output (`print_ready`). Do not install unrelated components.
- Verify that the `install_print` action is available in the current action_space before execution.

Current observations and environment feedback always override this skill.