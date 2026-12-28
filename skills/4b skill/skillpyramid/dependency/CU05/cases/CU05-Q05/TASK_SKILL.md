# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to achieve the required outputs `preview_ready` and `print_ready`, leveraging existing starting stock components (font_ready, glyph_ready, runtime_ready) and minimizing unnecessary installations.

## Possible Strategies
1. **Inspect current state** to confirm `preview_ready` and `print_ready` are not already available.
2. **Install missing components** directly (Preview and Print) since they are not in the starting stock.
3. **Submit** only after both components are confirmed as ready.

## Retrieved Lessons
- **sequential-component-dependency-chain**: Apply dependency-aware installation logic, but since Preview and Print are independent, no sequential dependencies are required.
- **dependency-cu05-cu05-r07**: Focus on target-specific installations (Preview and Print) without unnecessary steps.

## Execution Checklist
1. **Inspect** the current `available_outputs` to confirm `preview_ready` and `print_ready` are not already present.
2. **Install Preview** using `install_preview` if `preview_ready` is not in `available_outputs`.
3. **Install Print** using `install_print` if `print_ready` is not in `available_outputs`.
4. **Submit** using `submit_installation` only when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Avoid installing already-ready components** to prevent voiding the image.
- **Ensure sufficient work units** (at least 2 are required for this task).
- **Do not install redundant components** (e.g., components already in starting stock like `font_ready` or `runtime_ready`).
- **Submit only when both required outputs are confirmed** to avoid invalid submissions.

Current observations and environment feedback always override this skill.