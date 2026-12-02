# Install Preview and Print for Workstation Readiness

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to meet the required output criteria, leveraging existing starting stock components and ensuring sequential execution.

## Possible Strategies
1. **Inspect current state**: Verify that Preview and Print are not already ready.
2. **Install Preview**: Use the `install_preview` tool to install the component.
3. **Install Print**: Use the `install_print` tool to install the component.
4. **Submit**: Finalize the order once both components are ready.

## Retrieved Lessons
- **Sequential Installation**: Follow the order of installations to avoid missing prerequisites (sequential-component-installation-with-dependency-chains).
- **Starting Stock Check**: Confirm that Preview and Print are not in the starting stock (dependency-cu10-cu10-r14).

## Execution Checklist
1. **Inspect** the current state to confirm `preview_ready` and `print_ready` are not present in `available_outputs`.
2. **Install Preview** using `install_preview` if not already ready.
3. **Install Print** using `install_print` if not already ready.
4. **Submit** the installation via `submit_installation` once both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Avoid redundant installations**: Do not install components already in the starting stock (e.g., `font_ready`, `glyph_ready`, etc.).
- **Resource management**: Ensure sufficient work units are available for each installation step.
- **Prerequisite checks**: If an installation fails due to missing prerequisites, the image is voided and the order ends immediately.

Current observations and environment feedback always override this skill.