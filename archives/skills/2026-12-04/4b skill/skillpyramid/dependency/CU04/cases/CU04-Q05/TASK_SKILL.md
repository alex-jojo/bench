# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to achieve the required outputs `preview_ready` and `print_ready`, ensuring all prerequisites are met and no redundant installations occur.

## Possible Strategies
1. **Inspect Current State**: Verify which components are already ready using the `inspect` tool.
2. **Install Missing Components**: Install `preview_ready` and `print_ready` in sequence if they are not already ready.
3. **Submit When Ready**: Finalize the work order once both required outputs are confirmed.

## Retrieved Lessons
- **Dependency Management**: Install components in sequence to avoid conflicts (sequential-component-installation-for-required-output).
- **Resource Validation**: Ensure only missing components needed for the required output are installed (dependency-cu04-cu04-r11).
- **Single-Use Installation**: Avoid reinstalling components already ready to prevent voiding the image (dependency-cu04-cu04-r03).

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm current state. The available outputs include `font_ready`, `glyph_ready`, and `runtime_ready`. `preview_ready` and `print_ready` are not present.
2. **Install Preview**: Execute `install_preview` to produce `preview_ready`. This is required as it is not already ready.
3. **Install Print**: Execute `install_print` to produce `print_ready`. This is required as it is not already ready.
4. **Submit Installation**: Use `submit_installation` once both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Prerequisite Checks**: Ensure all prerequisites for `preview_ready` and `print_ready` are met before installation. If missing, the installation will void the image.
- **Work Unit Management**: Verify sufficient work units are available before installation. The starting resources include 11 work units, which should suffice for this task.
- **Avoid Redundancy**: Do not install components already ready (e.g., `font_ready`, `glyph_ready`, `runtime_ready`) as it will void the image.

Current observations and environment feedback always override this skill.