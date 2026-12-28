# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to achieve the required outputs, leveraging existing ready components and adhering to installation constraints.

## Possible Strategies
1. **Inspect Current State**: Verify the availability of required outputs and remaining resources.
2. **Install Missing Components**: Install Preview and Print in any order since they are independent, ensuring prerequisites are met.
3. **Submit When Ready**: Confirm both outputs are ready before submission.

## Retrieved Lessons
- **Dependency Management**: Use ordered-component-installation-for-output to ensure no missing prerequisites (Preview depends on runtime, glyph, font, screen; Print depends on layout).
- **Preview Readiness**: Follow dependency-cu06-cu06-r11 for installing Preview after its dependencies.
- **Print Readiness**: Avoid the failure in dependency-cu06-cu06-r14 by ensuring layout_ready is present.

## Execution Checklist
1. **Inspect**: Use `inspect` to confirm `preview_ready` and `print_ready` are not already available.
2. **Install Preview**: If not ready, use `install_preview` (requires runtime_ready, glyph_ready, font_ready, screen_ready).
3. **Install Print**: If not ready, use `install_print` (requires layout_ready, which is already present).
4. **Submit**: Use `submit_installation` only when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Single-Use Installation**: Do not reinstall already-ready components (e.g., `preview_ready` or `print_ready`).
- **Prerequisite Check**: Ensure all dependencies for Preview and Print are met before installation.
- **Work Unit Management**: Use work units only for necessary installations; avoid unnecessary steps.
- **Submission Validation**: Submit only when both required outputs are explicitly installed and ready.

Current observations and environment feedback always override this skill.