# Install Export, Preview, and Print for Required Outputs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components in the correct sequence to achieve the required outputs (`export_ready`, `preview_ready`, `print_ready`) when they are not already available. Ensure no prerequisites are missing and that components are not already ready before installation.

## Possible Strategies
1. **Inspect Current State**: Verify the availability of `export_ready`, `preview_ready`, and `print_ready` using the `inspect` tool.
2. **Install Missing Components**: If any of the required outputs are not ready, install them using the corresponding `install_export`, `install_preview`, or `install_print` tools.
3. **Submit When Ready**: Once all required outputs are confirmed as ready, submit the work order using `submit_installation`.

## Retrieved Lessons
- **Sequential Installation**: Install components in any order, as independent legal installations can be reordered (dependency-cu04-cu04-r11).
- **Prerequisite Check**: Ensure no prerequisites are missing before installation (sequential-component-installation-for-required-output).

## Execution Checklist
1. **Inspect**: Use `inspect` to confirm the current state of `export_ready`, `preview_ready`, and `print_ready`.
2. **Install Export**: If `export_ready` is not ready, execute `install_export`.
3. **Install Preview**: If `preview_ready` is not ready, execute `install_preview`.
4. **Install Print**: If `print_ready` is not ready, execute `install_print`.
5. **Submit**: Once all required outputs are confirmed as ready, execute `submit_installation`.

## Cautions
- **Check Readiness**: Ensure components are not already ready before installation to avoid voiding the image.
- **Work Units**: Verify sufficient work units are available for required installations.
- **Prerequisites**: Only install missing components needed for the required outputs; avoid unnecessary installations.
- **Submission**: Submit only when all required outputs are confirmed as ready in `available_outputs`.

Current observations and environment feedback always override this skill.