# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to achieve the required outputs `preview_ready` and `print_ready`, ensuring all prerequisites are met and the workstation is ready for use.

## Possible Strategies
1. **Inspect Current State**: Verify which components are already ready using `inspect`.
2. **Install Missing Components**: Install `install_preview` and `install_print` if they are not already ready.
3. **Submit When Ready**: Finalize the work order once both components are confirmed as ready.

## Retrieved Lessons
- **Sequential Installation**: Follow the pattern of installing components in a defined sequence to ensure dependencies are met (sequential-component-installation-pattern).
- **Prerequisite Check**: Ensure all prerequisites for `preview_ready` and `print_ready` are already present (dependency-cu04-cu04-r11).

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm the current state of `preview_ready` and `print_ready`.
2. **Install Preview if Missing**: If `preview_ready` is not in `available_outputs`, execute `install_preview`.
3. **Install Print if Missing**: If `print_ready` is not in `available_outputs`, execute `install_print`.
4. **Submit**: Once both `preview_ready` and `print_ready` are confirmed, use `submit_installation`.

## Cautions
- **Prerequisite Availability**: Ensure all required components (e.g., `runtime_ready`, `glyph_ready`, `screen_ready`) are already installed before attempting to install `preview_ready`.
- **Single-Use Installation**: Do not reinstall components that are already ready to avoid voiding the image.
- **Work Unit Management**: Monitor work units to ensure installations are executed within the available resources.
- **Order Flexibility**: While `preview_ready` may depend on certain components, `print_ready` can be installed independently if no prerequisites are missing.

Current observations and environment feedback always override this skill.