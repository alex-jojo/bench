# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation to achieve the required outputs of `preview_ready` and `print_ready`, given that `export_ready` is already available.

## Possible Strategies
1. **Inspect Current State**: Verify which components are already ready using the `inspect` tool.
2. **Install Missing Components**: Install `install_preview` and `install_print` if they are not already ready.
3. **Submit Installation**: Once all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed, submit the workstation.

## Retrieved Lessons
- **Dependency Management**: Install `preview_ready` only after all prerequisite components (runtime, glyph, font, text, layout, pdf) are installed, as unmet dependencies void the image.
- **Core Installation Pattern**: Use the `installation-sequence-core` to ensure components are installed in the correct order, leveraging shared patterns for efficiency.

## Execution Checklist
1. **Inspect Available Outputs**:
   - Use `inspect` to check if `preview_ready` and `print_ready` are already available.
   - Confirm that all prerequisite components (runtime, glyph, font, text, layout, pdf) are present in `available_outputs`.

2. **Install Missing Components**:
   - If `preview_ready` is not ready, install it using `install_preview`.
   - If `print_ready` is not ready, install it using `install_print`.
   - Ensure sufficient work units are available for installation (at least 2 work units required for both components).

3. **Submit Installation**:
   - After installing `preview_ready` and `print_ready`, use `submit_installation` to finalize the workstation.
   - Verify that all required outputs (`export_ready`, `preview_ready`, `print_ready`) are present in `available_outputs` before submission.

## Cautions
- **Avoid Voiding the Image**: Do not install components that are already ready or install them with missing prerequisites, as this voids the image and ends the order.
- **Work Unit Constraints**: Ensure there are enough work units available for installation. Installing components without sufficient work units has no effect.
- **Prerequisite Verification**: Confirm that all components required for `preview_ready` (runtime, glyph, font, text, layout, pdf) are installed before attempting `install_preview`.
- **Single-Use Installation**: Installing a component already ready or with missing prerequisites permanently voids the image and ends the order.

Current observations and environment feedback always override this skill.